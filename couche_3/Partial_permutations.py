from math import factorial

n = int(input('n : '))
k = int(input('k : '))

combinaison = factorial(n)//(factorial(k)*factorial(n-k))

print((factorial(k)*combinaison)%1000000)