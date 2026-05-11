import os
import platform
OS = platform.system()
operador = ''
while operador != 'x':
    if OS == 'Linux':
        os.system('clear') or None
    else:
        os.system('cls') or None
    a = int(input("Digite um inteiro:\n"))
    b = int(input("Digite outro iteiro:\n"))
    operador = input("Selecione o operador:\n[+]  Soma\n[-]  Subtração\n[*]  Multiplicação\n[**] Exponenciação\n[/]  Divisão\n[//] Divisão sem resto\n[%]  Mod (só o resto)\n[R]  Raiz Quadrada\n[x]  para sair\n")

    if operador == '+':
        calculo = a + b
        print(a, operador, b, '=', calculo)
        input()
    elif operador == '-':
        calculo = a - b
        print(a, operador, b, '=', calculo)
        input()
    elif operador == '*':
        calculo = a * b
        print(a, operador, b, '=', calculo)
        input()
    elif operador == '**':
        calculo = a ** b
        print(a, operador, b, '=', calculo)
        input()
    elif operador == 'R' or operador == 'r': #raiz quadrada
        calculo = a ** (0.5)                 #pra evitar importar math, uso potêcia de 0.5
        raiz = b ** (0.5)
        print("Raiz de",a,  '=', calculo)# como é operação unária, aplico o calculo nas duas variaveis
        print("Raiz de",b,  '=', raiz)
        input()
    elif operador == '/':
        if  b != 0:
            calculo = a / b
            print(a, operador, b, '=', calculo)
            input()
        else:
            print("Não é pssível divisões por ZERO!\n")#futuramente usar try except para b = 0
            input("Tecle para encerrar...")
            quit
    elif operador == '//':
        if  b != 0:
            calculo = a // b
            print(a, operador, b, '=', calculo)
            input()
        else:
            print("Não é pssível divisões por ZERO!\n")
            input("Tecle para encerrar...")
            quit
    elif operador == '%':
        if  b != 0:
            calculo = a % b
            print(a, operador, b, '=', calculo)
            input()
        else:
            print("Não é pssível divisões por ZERO!\n")
            input("Tecle para encerrar...")
            quit
    elif operador == 'x' or operador == 'X':
        quit
    else:
        print("Opção inválida!\n")
        operador = input("Digite uma opção válida:\n")
