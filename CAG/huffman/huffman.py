import heapq
import json
import os
import time
from collections import Counter


class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(freq_dict):
    if not freq_dict:
        return None
    heap = [HuffmanNode(char, freq) for char, freq in freq_dict.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)
    return heap[0]


def generate_codes(node, current_code="", codes=None):
    if codes is None:
        codes = {}
    if node is None:
        return codes
    if node.char is not None:
        codes[node.char] = current_code if current_code else "0"
        return codes
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)
    return codes


def pack_bits(bit_string):
    padding = (8 - len(bit_string) % 8) % 8
    padded_bits = bit_string + ("0" * padding)
    byte_array = bytearray()
    for i in range(0, len(padded_bits), 8):
        byte_array.append(int(padded_bits[i:i + 8], 2))
    return bytes(byte_array), padding


def compress_file(input_path, output_path):
    start_time = time.perf_counter()
    with open(input_path, 'r', encoding='utf-8') as f:
        text = f.read()

    if not text:
        with open(output_path, 'wb') as out:
            out.write(b"")
        return (time.perf_counter() - start_time) * 1000, 0

    freq_dict = dict(Counter(text))
    root = build_huffman_tree(freq_dict)
    codes = generate_codes(root)

    bit_string = "".join(codes[ch] for ch in text)
    packed_bytes, padding = pack_bits(bit_string)

    header_data = json.dumps({"freq": freq_dict, "padding": padding}).encode('utf-8')
    header_size = len(header_data)

    with open(output_path, 'wb') as out:
        out.write(header_size.to_bytes(4, byteorder='big'))
        out.write(header_data)
        out.write(packed_bytes)

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return elapsed_ms, len(packed_bytes)


def decompress_file(input_path, output_path):
    start_time = time.perf_counter()
    with open(input_path, 'rb') as f:
        raw = f.read()

    if not raw:
        with open(output_path, 'w', encoding='utf-8') as out:
            out.write("")
        return (time.perf_counter() - start_time) * 1000

    header_size = int.from_bytes(raw[:4], byteorder='big')
    header = json.loads(raw[4:4 + header_size].decode('utf-8'))
    freq_dict = header["freq"]
    padding = header["padding"]
    compressed_bytes = raw[4 + header_size:]

    root = build_huffman_tree(freq_dict)
    bit_string = "".join(f"{byte:08b}" for byte in compressed_bytes)
    if padding > 0:
        bit_string = bit_string[:-padding]

    decoded_chars = []
    if root.left is None and root.right is None:
        decoded_chars = [root.char] * len(bit_string)
    else:
        current = root
        for bit in bit_string:
            current = current.left if bit == '0' else current.right
            if current.char is not None:
                decoded_chars.append(current.char)
                current = root

    with open(output_path, 'w', encoding='utf-8') as out:
        out.write("".join(decoded_chars))

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return elapsed_ms


def run_benchmark(filepath):
    compressed_path = filepath + ".huff"
    decompressed_path = filepath.replace(".txt", "_decoded.txt")

    comp_time, data_only_bytes = compress_file(filepath, compressed_path)
    decomp_time = decompress_file(compressed_path, decompressed_path)

    with open(filepath, 'r', encoding='utf-8') as f1, \
         open(decompressed_path, 'r', encoding='utf-8') as f2:
        is_identical = (f1.read() == f2.read())

    orig_size = os.path.getsize(filepath)
    comp_size = os.path.getsize(compressed_path)
    ratio = (comp_size / orig_size * 100) if orig_size > 0 else 0.0
    savings = (100.0 - ratio) if orig_size > 0 else 0.0

    print(f"Файл: {filepath}")
    print(f"  Початковий розмір:         {orig_size} байт")
    print(f"  Стиснені дані (без шапки): {data_only_bytes} байт")
    print(f"  Повний розмір (.huff):     {comp_size} байт")
    print(f"  Коефіцієнт стиснення (K):  {ratio:.2f}% (Економія: {savings:.2f}%)")
    print(f"  Час стиснення / розпак.:   {comp_time:.2f} мс / {decomp_time:.2f} мс")
    print(f"  Коректність відновлення:   {'Успішно' if is_identical else 'ПОМИЛКА'}\n")


if __name__ == "__main__":
    test_files = [
        "test_empty.txt", "test_single.txt", "test_small.txt",
        "test_repeat.txt", "test_medium.txt", "test_large.txt"
    ]
    for file in test_files:
        if os.path.exists(file):
            run_benchmark(file)
        else:
            print(f"[Увага] Файл {file} не знайдено.\n")