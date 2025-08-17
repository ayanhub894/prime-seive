def seive(num):  
    prime = [True for i in range(num+1)] 
    b = 2 
    while (b* b <= num): 
        if (prime[b] == True): 
            for i in range(b * b, num + 1, b): 
                prime[i] = False 

        b += 1 

    for b in range(2, num+1): 
        if prime[b]: 
            print(b) 

number = int(input("Enter a number: ")) 
print("The following are prime numbers smaller than or equal to", number) 
print("seive of number is", seive(number))

