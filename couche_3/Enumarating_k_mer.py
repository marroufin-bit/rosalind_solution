compteur_line = 0
bases = []
with open("rosalind_lexf.txt") as file:
    for line in file:
        compteur_line +=1
        if compteur_line == 1:
            bases = line.split()
        else:
            n = int(line.strip())

result = ['']

for i in range(n):
    tmp_list = []
    for mot in result:
        for base in bases:
            tmp_list.append(mot+base)
    result=tmp_list

print(*result)




    