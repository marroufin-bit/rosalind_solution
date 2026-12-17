from math import log10

compteur_line = 0
seq = ""
list_prob = []
with open("rosalind_prob.txt") as file:
    for line in file:
        compteur_line +=1
        if compteur_line == 1:
            seq = line.strip()
        else:
            list_prob = line.split()

list_prob = [float(x) for x in list_prob]
result = []
n_GC = seq.count('G') + seq.count('C')
n_AT = seq.count('A') + seq.count('T')

for prob_GC in list_prob:
    prob_G = prob_GC/2
    prob_A = (1 - prob_GC)/2
    result.append(round(n_GC*log10(prob_G)+n_AT*log10(prob_A),3))

print(*result)

