def isPrime(n):
    i=1
    if n<=1:
        return False
    while i<=n:
        if n%i==0:
            return True
            break
        i+=1
n=int(input("Enter a number:"))
print(isPrime(n))