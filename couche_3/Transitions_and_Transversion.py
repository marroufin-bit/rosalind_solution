seq_list =[]

with open("rosalind_tran.txt") as file:
    seq = ''
    for line in file:
        line = line.strip()
        if line.startswith('>'):
            if seq:
                seq_list.append(seq)
                seq = '' 
        else:
            seq += line
    if seq:
        seq_list.append(seq)

print(seq_list)
n_transitions = 0 
n_transversions = 0

set_transitions = {('A', 'G'), ('G', 'A'), ('C', 'T'), ('T', 'C')}

for base_1,base_2 in zip(seq_list[0],seq_list[1]):
    if base_1 != base_2:
        if (base_1,base_2) in set_transitions:
            n_transitions +=1
        else :
            n_transversions +=1 

print(n_transitions/n_transversions)