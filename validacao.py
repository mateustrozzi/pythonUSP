def valida_str(item):
    if item.isalnum() == True or item.isalpha() == True:
        return item
    else:
        print("Há um erro na sua string!")
        return 

    
def main():
    
    nomeProduto = input('Digite o nome do produto:\n')
    valida_str(nomeProduto)
    print(nomeProduto)
