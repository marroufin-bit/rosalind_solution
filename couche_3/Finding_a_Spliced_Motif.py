seq_list =[]

with open("rosalind_sseq.txt") as file:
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

target = seq_list[0]
query = seq_list[1]
result = []
starting_pos = 0

for base in query:
    result.append(target.find(base,starting_pos)+1)
    starting_pos = target.find(base,starting_pos) + 1

print(*result)