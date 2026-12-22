import math


number = int(input('Number : '))
list_number = []
for i in range(1,number+1):
    list_number.append(i)

def permutation(test):
    if len(test) == 1:
        return [test]
    else:
        res = []
        for i in range(len(test)):
            reste = test[:i]+test[i+1:]
            sous_perm=permutation(reste)
            for p in sous_perm:
                res.append([test[i]]+p)
    return res


print(math.factorial(number))

for el in permutation(list_number):
    print(*el)