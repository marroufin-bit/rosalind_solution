compteur_line = 0
adjacency_list = []
with open("rosalind_tree.txt") as file:
    for line in file:
        compteur_line += 1
        if compteur_line == 1:
            total_node = int(line)
        else :
            adjacency_list.append(line.split()) 


list_cluster = []

for edge in adjacency_list:
    temp_set = set(edge)
    new_cluster = []
    for cluster in list_cluster:
        if not temp_set.isdisjoint(cluster) :
            temp_set.update(cluster)
        else : 
            new_cluster.append(cluster)
    new_cluster.append(temp_set)
    list_cluster = new_cluster

node_connected = sum(len(cluster) for cluster in list_cluster)
non_connected_node = total_node - node_connected

print(len(list_cluster) + non_connected_node -1)