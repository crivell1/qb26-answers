# week 11 script to generate De Bruijn graphs

import sys

### Helper function from assignment ###
import networkx
import matplotlib.pyplot as plt

def save_graph(graph, fname):
    G = networkx.DiGraph()
    nx_edges = []
    labels = {}
    for node, edges in graph.items():
        for edge, label in edges.items():
            nx_edges.append((node, edge, 1))
            labels[(node, edge)] = label
    G.add_weighted_edges_from(nx_edges)
    pos = networkx.planar_layout(G)
    plt.figure(figsize=(12,12))
    networkx.draw_networkx(
        G,
        pos,
        with_labels=True,
        arrows=True,
        node_size=1500,
        font_size=12,
        font_weight='bold',
        edge_color='gray',
        node_color='lightgray',
        connectionstyle="arc3,rad=0.1"
    )
    networkx.draw_networkx_edge_labels(G, pos, edge_labels=labels, label_pos=0.3)
    plt.axis('off')
    plt.tight_layout()
    # plt.show() # had to comment this out so that the script would run without needing to close the graph window
    plt.savefig(fname)

### ###


clean_reads = sys.argv[1]
repeat_reads = sys.argv[2]
k = int(sys.argv[3])

def get_kmers(read, k):
    # returns a list of all overlapping k-mers of length k from a single read
    kmer_list = []
    for line in open(read):
        line = line.strip()
        for i in range(len(line) - k + 1):
            kmer_list.append(line[i:i+k])

    return kmer_list

def build_debruijn_graph(kmers):
    # returns a De Bruijn graph as a dictionary of nodes and edges
    # For each k-mer, the prefix (first k-1 characters) should point to the suffix (last k-1 characters)
    # key = prefix, value = dictionary of suffixes and their counts
    dict = {}
    for kmer in kmers:
        prefix = kmer[:-1]
        suffix = kmer[1:]
        if prefix not in dict:
            dict[prefix] = {}
        if suffix not in dict[prefix]:
            dict[prefix][suffix] = 0 # adding a new suffix to the prefix with a count of 0 - helps when no outgoing edges exist for a node
        dict[prefix][suffix] += 1

    return dict

def start_node(dict):
    # returns the starting node of the De Bruijn graph
    # The starting node is the node with no incoming edges - i.e. no incoming -> no suffixes point to it
    prefix_list = []
    suffix_list = []
    starting_node = None
    for key, items in dict.items():
        prefix_list.append(key)
        suffix_list.extend(items.keys())
    for prefix in prefix_list:
        if prefix not in suffix_list:
            starting_node = prefix
            break
    return starting_node

def walk_graph(graph, start_node):
    # returns a list of nodes in the order they are visited in a walk through the graph
    # The walk should start at the starting node and continue until there are no more outgoing edges
    walk = []
    current_node = start_node
    walk.append(current_node) # add the starting node to the walk
    while current_node in graph:
        next_nodes = graph[current_node]
        if next_nodes == {}:
            break
        next_node = max(next_nodes, key=next_nodes.get) # get the next node which has the highest count of outgoing edges
        
        walk.append(next_node[-1]) # add the last letter only to the walk (the first k-1 letters are already in the current node)
    
        current_node = next_node # move to the next node

    return ''.join(walk)



## cleaned_reads run

k = 5
all_kmers = get_kmers(clean_reads, k) # k = 5
# print(all_kmers) # testing print statement to see if the kmers are being generated correctly


DBG_dict = build_debruijn_graph(all_kmers)
save_graph(DBG_dict, "debruijn_graph_clean.png") # commented out the show plot method in the save_graph function so that the script would run without needing to close the graph window
# print(DBG_dict) # testing print statement to see if the De Bruijn graph is being generated correctly

start = start_node(DBG_dict)
# print(start) # testing print statement to see if the starting node is being generated correctly
walk = walk_graph(DBG_dict, start)
print(walk)

# ## repeat_reads run

k = 5
repeat_kmers = get_kmers(repeat_reads, k) # k = 5

DBG_dict_repeat = build_debruijn_graph(repeat_kmers)
save_graph(DBG_dict_repeat, "debruijn_graph_repeat.png")

# start_repeat = start_node(DBG_dict_repeat)          # This was said to not work as it is, but I will still run it and Ctrl+C the first time through
# walk_repeat = walk_graph(DBG_dict_repeat, start_repeat)
# print(walk_repeat)

