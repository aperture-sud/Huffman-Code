# Huffman Text Compressor

A lossless text compression tool built from scratch in Python using the Huffman coding algorithm. It reads a plain text file, constructs a Huffman tree from character frequencies, encodes the text into a compact binary representation, writes it to a binary file, and can read that file back and fully reconstruct the original text.

---

Huffman coding assigns shorter binary codes to characters that appear more often and longer codes to characters that appear rarely. The result is a binary file that takes fewer bits to store than the original ASCII text.

The program walks through the full pipeline in one run:

1. Reads the input text file
2. Counts how often each character appears
3. Builds a Huffman tree using a min-heap
4. Generates a binary code for each character
5. Encodes the entire text as a binary string
6. Pads the binary string to a whole number of bytes and writes it to a binary file
7. Reads that binary file back
8. Strips the padding and decodes the bit string by traversing the tree
9. Prints the reconstructed text and compression statistics

---

## File structure

```
huffman_code/
├── huffman.py            # Core algorithm: Node class, tree construction, code generation, tree printer
├── text_compressor.py    # Main script: encoding, decoding, binary file I/O, statistics
├── input.txt             # Sample input text used for testing
├── compressed_visual.txt # Raw binary string written out as text (for inspection)
└── input.zip             # Binary compressed output produced by the program
```

### huffman.py

| Function | Purpose |
|---|---|
| `Node` | Tree node holding a character, its frequency, and left/right children |
| `freq_counter(text)` | Counts how many times each character appears in the text |
| `create_huffman_tree(freq_table)` | Builds the Huffman tree using a min-heap (O(n log n)) |
| `create_huffman_tree_naive(freq_table)` | Alternate naive build using repeated sorting (O(n² log n)) |
| `generate_huffman_code(node)` | Recursively traverses the tree to produce the binary code for each character |
| `print_tree(node)` | Prints a sideways view of the tree in the terminal |

### text_compressor.py

| Function | Purpose |
|---|---|
| `encode(text, codes)` | Replaces each character with its Huffman code to produce a binary string |
| `decode(encoded_text, root)` | Walks the tree bit by bit to recover the original characters |
| `add_padding(encoded_text)` | Pads the binary string to a multiple of 8 bits for byte-aligned storage |
| `get_byte_array(padded_encoded_text)` | Converts the padded binary string into a byte array |
| `save_compressed_file(encoded_text, output_file)` | Writes the compressed data to a binary file |
| `read_compressed_file(input_file)` | Reads the binary file back into a bit string |
| `remove_padding(padded_encoded_text)` | Strips the padding bits to recover the original encoded string |
| `compression_ratio(original_text, compressed_file)` | Computes and prints size comparison between original and compressed |

---

## How to run

```bash
python text_compressor.py
```

The program is interactive. It will ask for input at three points:

```
Enter text file to compress: input.txt
Enter your compressed filename: output.bin
Enter your compressed filename to decode: output.bin
```

You can name the compressed file anything. The same filename is used for both writing and reading back.

---

## What the output looks like

The program prints each stage of the pipeline to the terminal.

**Character frequency table**

```
== Character frequency table ==

D:1
i:3
p:2
l:2
o:2
m:1
a:3
...
```

**Huffman tree** (printed sideways, right subtree on top)

```
== Huffman Tree ==

               [e:18]
          [92]
               [ :17]
     [183]
               [i:9]
          [91]
               ...
[366]
     ...
```

Each leaf shows `[character:frequency]`. Internal nodes show only their combined frequency.

**Huffman codes**

```
== Huffman codes ==

D:11010010
i:0101
p:11010
l:11011
o:1100
...
```

More frequent characters receive shorter codes.

**Encoded text**

```
== Encoded text ==

10011101111000101111111011000000101110101011101110011001111111...
```

The full text as a continuous binary string.

**After saving and reading back**

```
Compressed data saved into output.bin

== Binary data (compressed file) ==

10011101111000101111111011000000101110101011101110011001111111...

== Encoded data after removing padding ==

10011101111000101111111011000000101110101011101110011001111111...
```

The decoded text is then printed, which should exactly match the original input.

**Compression statistics**

```
== Compression Statistics ==

Original size: 2928 bits
Compressed size: 1736 bits
Compression ratio: 0.59 bits
Number of bits saved: 1192 bits
```

A ratio below 1.0 means the file was made smaller. The more skewed the character frequency distribution, the better the compression.

---

## Notes

- The Huffman tree is built fresh from the input each time the program runs. The tree is not saved to the compressed file, so the same program session must be used to both compress and decompress.
- The naive tree builder (`create_huffman_tree_naive`) is included for reference. The heap-based version (`create_huffman_tree`) is what the main script uses.
- Compression works best on text with a highly uneven distribution of characters. Short or highly varied inputs may compress poorly.
