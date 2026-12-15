from math import factorial

seq = ""
with open("rosalind_grph.txt") as file:
    for line in file:
        line = line.strip()
        if line.startswith('>'):
            pass
        else:
            seq += line


Combinaison_of_A = factorial(seq.count('A'))
Combinaison_of_C = factorial(seq.count('C'))

print(Combinaison_of_A*Combinaison_of_C)



