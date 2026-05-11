# -*- coding: utf-8 -*-
import platform
import re
import time
from bs4 import BeautifulSoup
import pandas as pd
from lxml import etree
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from time import sleep
import json
import gspread
from datetime import datetime
import time
import subprocess
# import winotify as toast

# mecanismo para contagem de tempo de execução
start = time.time()
now = datetime.now()
ini = now.strftime('%H:%M')
# adquire o sistema operacional
sistema = platform.system()

# cria o dicionário que receberá os dados
dicFrees = {'hora': [], 'data': [], 'tardio': [], 'GTD': [], 'APP': [], 'Torneio': [], 'senha': [], 'info': []}

# login no Google Workspace
if sistema == 'Windows':
    gc = gspread.service_account(filename=r'C:\Users\Usuário\PycharmProjects\Scrapping\service_account.json')
else:
    gc = gspread.service_account(filename=r'/data/data/com.termux/files/home/Scrapping/service_account.json')

# abre e limpa os dados que já estão na planilha
name = 'Freerolls'
sh = gc.open(name).get_worksheet(0)

# Preparação do navegador para cliques em botões

options = Options()
driver = None

# teste para verificar Sistema operacional - Preparação para uso no Android (Termux)
if sistema != "Windows":
    # Caso não windows opções para o navegador Chromium
    options = webdriver.ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--headless=new')

    driver = webdriver.Chrome(options=options)
else:
    # Caso windows opções para o navegador Edge
    options.add_argument('--headless')  # impede que o navegador abra uma janela gráfica
    driver = webdriver.Edge(options=options)

driver.get('https://freerollpass.com/')
log_click = 0
for i in range(1, 10):  # 10 foi usado pq dificilmente vai passar de 5, implementação com while falhou
    try:
        sleep(1.5)
        driver.find_element(By.XPATH, '//*[@id="loadmore"]/button').click()
        log_click += 1
        # print('Clique nº ', log_click)  # log
    except Exception as erro:
        # print(erro.__class__)
        break

# integrando selenium e beautifulsoup

site = driver.page_source
soup = BeautifulSoup(site, 'html.parser')

# verificando quantos jogos estão anunciados no site

dom = etree.HTML(str(soup))
qtd = int(dom.xpath('//*[@id="scroll-top"]/tbody/tr/td[1]')[0].text)
# print('São esperados ', qtd, 'resultados para a busca')  # log
count = 0
for i in range(1, log_click - 1):
    soup = BeautifulSoup(site, 'html.parser')
    jogos = soup.find_all('li', class_=re.compile('row bg-list'))
    for jogo in jogos:
        count += 1
        if count >= qtd:
            break
        hora = jogo.find('div', class_=re.compile('f-size-30-576-40')).get_text().strip()
        data = jogo.find('div', class_=re.compile('f-size-15-576-20')).get_text().strip().replace('.', '/')
        # Testa se tem alguma informação sobre registros tardios
        if jogo.find('span', class_=re.compile('f-weight-500')) is None:
            tardio = 'sem informação'
        else:
            tardio = jogo.find('span', class_=re.compile('f-weight-500')).get_text().strip()

        GTD = jogo.find('div', class_=re.compile('pt-1 f-size-30-576-40 f-weight-500 c-yellow')).get_text().strip()
        APP = jogo.find('div', class_=re.compile('title-room')).get_text().strip()
        Torneio = jogo.find('span', class_=re.compile('fl-text-name')).get_text().strip()
        # Testa se tem alguma informação vazia em senhas
        if jogo.find('strong', class_=re.compile('d-inline-block f-weight-500 c-red-1')) is None:
            senha = "Não requerida"
        else:
            senha = jogo.find('strong', class_=re.compile('d-inline-block f-weight-500 c-red-1')).get_text().strip()

        # Testa se tem alguma informação vazia
        if jogo.find('div', class_=re.compile('d-table')) is None:
            info = ''
        else:
            info = jogo.find('div', class_=re.compile('d-table')).get_text().strip()

        # Insere os dados coletados no dicionário
        dicFrees['hora'].append(hora)
        dicFrees['data'].append(data)
        dicFrees['tardio'].append(tardio)
        dicFrees['GTD'].append(GTD)
        dicFrees['APP'].append(APP)
        dicFrees['Torneio'].append(Torneio)
        dicFrees['senha'].append(senha)
        dicFrees['info'].append(info)

# transforma o dicionário em um dataframe com pandas
df = pd.DataFrame(dicFrees)
# limpa os dados do scrapping anterior
sh.batch_clear(['A4:H'])
sh.update_cell(2, 8, str("Atualizando.."))
count = 0

# Apensa linha a linha do dataframe na planilha do Google
for linha in df.values:
    # trava para evitar que repita algum dado
    count += 1
    if count == qtd:
        break
    time.sleep(0.9)  # Limita a velocidade para não estourar a cota de inserções por minuto na planilha
    sh.append_row(linha.tolist(), table_range="A4")

# cria carimbo de atualização com data e hora

now = datetime.now()
data = now.strftime('%d/%m/%Y')
hora = now.strftime('%H:%M')
carimbo = str('última atualização: ' + data + ' às ' + hora)

# insere na planilha o carimbo de atualização na célula H2

sh.update_cell(2, 8, str(carimbo))

end = time.time()
tempo = str(round((end - start)/60, 2)) + ' minutos'
# print(f'Executado em {int((end - start) // 60)}:' 
#    f'{int((end - start) % 60)} minutos'
#    )
min = int((end - start) // 60)
seg = int((end - start) % 60)
if sistema != 'Windows':

    iniciar = 'termux-notification'
    msg = '-c'
    mensagem = str(count)
    mensagem += ' inserções feitas na planilha.\n'
    mensagem = 'Tempo de execução: '
    mensagem += str(min)
    mensagem += ':'
    mensagem += str(seg)
    mensagem += 'minutos.'
    img_ = '--image-path'
    img = '/data/data/com.termux/files/home/Scrapping/fim.png'
    action = '--action'
    comando = 'termux-open-url'
    comando += ' https://docs.google.com/spreadsheets'
    comando += '/d/'
    comando += '1CwCehhrGaZWrVoW14Eit0nIqv37vwBaHfsmSjLdvf8w'
    titulo = 'Dados extraídos com sucesso!'

    subprocess.run([
        iniciar,
        msg,
        mensagem,
        img_,
        img,
        action,
        comando
    ])

