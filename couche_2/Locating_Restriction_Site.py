seq = ""
with open("rosalind_revp.txt") as file:
    for line in file:
        line = line.strip()
        if line.startswith('>'):
            pass
        else:
            seq += line

def is_palindrome(sequence):
    reverse_seq = sequence[::-1].translate(str.maketrans('ACGT', 'TGCA'))
    if sequence == reverse_seq:
        return True
    else : 
        return False

result = []

for i in range(len(seq)-3):
    for j in range(4,13):
        if  i+j <= len(seq) and is_palindrome(seq[i:i+j]):
            result.append([i+1,j])

for el in result:
    print(*el)
