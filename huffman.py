import heapq
# Node: char, freq, left, right
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    #magic method
    def __lt__(self, other_node):
        return self.freq < other_node.freq


# Frequency counter: {char, freq}
def freq_counter(text):
    counter = {}
    for ch in text:
        # if ch.isspace(): # ignore white spaces
        #     continue

        if ch in counter:
            counter[ch] += 1
        else:
            counter[ch] = 1
    return counter

# Tree construction: Pick two lowest frequency nodes
# Example
# freq_table = {'C':1, 'A':2, 'D':5}, nodes = [('C':1), ('A':2), ('D':5)]
# pick two smallest: ['C':1, 'B':2], remaining ['A':5]
# combine ['C':1, 'B':2] into merge_node[3]
# Append this to freq_code to get {'A':5, [3]}, after sorting nodes will look like, [[3], ('A':5)]
# This approach has complexity O(n^2 logn), because sort takes O(nlogn), and it is done n times
def create_huffman_tree_naive(freq_table):
    nodes = []
    #create initial nodes
    for char, freq in freq_table.items():
        nodes.append(Node(char, freq))

    #iteratively combine nodes bottom up
    while (len(nodes) > 1):
        #during creating the tree, need to sort and combine
        nodes.sort(key = lambda x: x.freq)

        left = nodes.pop(0) # smallest
        right = nodes.pop(0) # second smallest

        #merge_node
        merged = Node(None, left.freq+right.freq)
        merged_left = left
        merged_right = right

        nodes.append(merged)

    root = nodes[0]
    return root

# Approach 2 using min heap
def create_huffman_tree(freq_table):
    heap = []
    #create initial nodes
    for char, freq in freq_table.items():
        node = Node(char, freq)
        heapq.heappush(heap, node)

    #iteratively combine nodes bottom up
    while (len(heap) > 1):

        left = heapq.heappop(heap) # smallest
        right = heapq.heappop(heap) # second smallest

        #merge_node
        merged = Node(None, left.freq+right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap ,merged)

    root = heap[0]
    return root

# Huffman code generation
# Repeatedly traverse the tree from root towards left and right until leaf node is found
def generate_huffman_code(node, current_code='', codes=None):
    if node is None: #Final dictionary
        return codes
    
    if codes is None: #new empty dictionary
        codes = {}
    
    if node.char is not None: #if leaf node is reached
        codes[node.char] = current_code

    # recursion calls
    generate_huffman_code(node.left, current_code+'0', codes)
    generate_huffman_code(node.right, current_code+'1', codes)

    return codes


def print_tree(node, level=0):
    if node is None:
        return
    
    # print right child
    print_tree(node.right, level+1)

    # print root
    if node.char is None:
        print("     "*level + f"[{node.freq}]")
    else:
        print("     "*level + f"[{node.char}:{node.freq}]")

    # print left child
    print_tree(node.left, level+1)

#main
# text = input("Please enter some text: ")
# freq_table = freq_counter(text)
# print(freq_table)
# root = create_huffman_tree(freq_table)
# print_tree(root) # printing the tree
# codes = generate_huffman_code(root)
# print(root.freq)
# print(codes)