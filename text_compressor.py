from huffman import *

# Encode the text: plain text to binary
def encode(text, codes):
    encoded_text = ""
    for ch in text:
        # if ch.isspace(): # to ignore white spaces
        #     continue
        encoded_text += codes[ch]
        
    return encoded_text
    

# Decode the text: Binary to plain text
def decode(encoded_text, root):
    decoded_text = ""

    curr = root
    for bit in encoded_text:

        # move left
        if bit == "0":
            curr = curr.left
        # move right
        elif bit == "1":
            curr = curr.right
        
        if curr.char is not None:
            # means leaf reached
            decoded_text += curr.char

            # reset current to root
            curr = root

    return decoded_text

# Binary writing and reading
# Add padding to make full byte chunks
def add_padding(encoded_text):
    #number of extra bits for paddding
    extra_padding = (8 - len(encoded_text)%8)%8

    encoded_text += "0" * extra_padding #adding extra zeroes

    padding_info = f"{extra_padding:08b}" #store meta data

    #prefix meta data
    encoded_ext = padding_info + encoded_text

    return encoded_text

# Make byte array of chunks
def get_byte_array(padded_encoded_text):
    byte_array = bytearray()

    # Process 8 bit blocks
    for i in range(0, len(padded_encoded_text), 8):
        byte_info = padded_encoded_text[i:i+8]
        byte_array.append(int(byte_info, 2))

    return byte_array

# Store binary compressed data
def save_compressed_file(encoded_text, output_file):
    # Add padding
    padded_encoded_text = add_padding(encoded_text)

    # convert to byte blocks
    byte_array = get_byte_array(padded_encoded_text)


    print(f"\nCompresssed data saved into {output_file}")

    # write binary data
    with open(output_file, "wb") as f:
        f.write(bytes(byte_array))

# Reading binary blocks
def read_compressed_file(input_file):
    bit_string = ""

    with open(input_file, "rb") as f:
        byte = f.read(1) # read one byte at a time

        while byte:
            # Convert byte to binary and make it string
            bits = bin(ord(byte))[2:].rjust(8, "0")
            bit_string += bits

            byte = f.read(1) #read next byte

    return bit_string

# Remove padding information
def remove_padding(padded_encoded_text):
    padding_info = padded_encoded_text[:8] #extract prefixed padding info

    extra_padding = int(padding_info, 2) #convert to integer

    # remove prefixed padding info
    padded_encoded_text = padded_encoded_text[8:]

    # final encoded text after suffix removed
    final_encoded_text = padded_encoded_text[:-extra_padding]

    return final_encoded_text

                   


# Compression ratio
def compression_ratio(original_text, compressed_file):
    original_bits = len(original_text)*8

    import os

    compressed_bits = os.path.getsize(compressed_file)*8

    ratio = compressed_bits/original_bits
    saved_bits = original_bits - compressed_bits


    print("\n == Compression Statistics == \n")
    print(f"Original size: {original_bits} bits")
    print(f"Compressed size: {compressed_bits} bits")
    print(f"Compression ratio: {ratio:.2f} bits")
    print(f"Number of bits saved: {saved_bits} bits")



# main
print("\n == Mini text compressor == \n")

# Read input file:
filename=input("Enter text file to compress: ")
with open(filename, "r") as f:
    text = f.read() # Plain text

print("Original text: \n")
print(text)

freq_table = freq_counter(text)
print("\n == Character frequency table == \n")
for ch, freq in freq_table.items():
    print(f"{ch}:{freq}")

# print huffman tree:
root = create_huffman_tree(freq_table)
print("\n == Huffman Tree == \n")
print_tree(root)

# print huffman code for each character
codes = generate_huffman_code(root) # Huffman codes
print("\n == Huffman codes == \n")
for ch, code in codes.items():
    print(f"{ch}:{code}")

encoded_text = encode(text, codes)
print("\n == Encoded text == \n")
print(encoded_text)

# with open("compressed_visual.txt", "w") as f:
#     f.write(encoded_text)

# print("\n == Reading Encoded data(compressed file) == \n")
# with open("compressed_visual.txt", "r") as f:
#     encoded_data = f.read()

# print("\n == Decoded text == \n")
# decoded_text = decode(encoded_data, root)
# print(decoded_text)

comp_file = input("Enter your compressed filename: ")
save_compressed_file(encoded_text, comp_file)

comp_file = input("Enter your compressed filename to decode: ")
bit_string = read_compressed_file(comp_file)

print("\n == Binary data(compressed file) == \n")
print(bit_string)

# Remove padding
encoded_from_file = remove_padding(bit_string)


print("\n == Encoded data after removing padding == \n")
print(encoded_from_file)

decoded_text = decode(encoded_from_file, root)
print(decoded_text)

compression_ratio(text, comp_file)