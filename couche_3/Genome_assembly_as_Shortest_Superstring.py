seq_list =[]

with open("rosalind_long.txt") as file:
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

superstring = seq_list.pop(0)

while seq_list:
    target = seq_list[0]
    seq_list.pop(0)
    window = len(target)//2 +1
    found = False
    Start = superstring[0:window]
    End = superstring[len(superstring)-window:]
    for i in range(len(target)-window+1):
        if found == True :
            break
        elif Start == target[i:i+window] and superstring.startswith(target[i:]):
            superstring = target[0:i]+superstring
            found = True
        elif End == target[i:i+window] and superstring.endswith(target[:i+window]):
            superstring = superstring + target[i+window:]
            found = True
    if found == False:
        seq_list.append(target)

print(superstring)

