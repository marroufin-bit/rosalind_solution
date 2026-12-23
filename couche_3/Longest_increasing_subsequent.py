compteur_line = 0

permutation = []
with open("rosalind_lgis.txt") as file:
    for line in file:
        compteur_line +=1
        if compteur_line == 1:
            n = int(line.strip())
        else:
            permutation = line.split()
            permutation = [int(x) for x in permutation]

result_increasing = []

for i in range(len(permutation)):
    tmp_list = []
    for el in result_increasing:
        
        if permutation[i]> el[-1]:
            tmp_list.append(el+[permutation[i]])

    if tmp_list:
        result_increasing.append(max(tmp_list,key=len))
    else :
        result_increasing.append([permutation[i]])


result_decreasing = []

for i in range(len(permutation)):
    tmp_list = []
    for el in result_decreasing:
        if permutation[i]< el[-1]:
            tmp_list.append(el+[permutation[i]])

    if tmp_list:
        result_decreasing.append(max(tmp_list,key=len))
    else :
        result_decreasing.append([permutation[i]])


print(*max(result_increasing,key=len))
print(*max(result_decreasing,key=len))

















    

    
