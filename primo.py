def maior_primo(n):
    i = 1
    cont = 0
    while i != n:
        #print("n=",n,"%",i,"=",n%i)
        if n % i == 0:            
            cont += 1
            if cont > 2:
                n = n - 1
                #print("n",n)
                #print("cont",cont)
            
                
        i = i + 1
    return n
    
            
#main
#num = int(input("Digite um número:\n"))
#while primo(num) == False:
    #print("#main_num=",num,"primo(num)=",primo(num))
    #num = num - 1
    #if primo(num) == True:
        #print("aqui entra o break")
        #break
#print(num)
