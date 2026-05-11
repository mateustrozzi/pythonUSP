def maior_primo(n):
    is_primo = container = 0
    i = 1
    while i <= n:
        print("n:",n,"i:", i,"is_primo:", is_primo,"container:",container)
        if n % i == 0:
            is_primo = is_primo + 1
        i += 1   
        if is_primo < 3 and i == n:
            container = n
                    
    return container
        
    
