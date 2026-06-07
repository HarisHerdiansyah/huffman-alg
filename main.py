from huffman import HuffmanProcessor
import os
import time


def main():
  file_path = input('File path: ')
  out_path = input('Output filename (without extension): ')

  with open(file_path, 'r', encoding='utf-8') as file:
    text = file.read()

  processor = HuffmanProcessor()

  fit_start = time.perf_counter()
  processor.fit(text)
  fit_end = time.perf_counter()
  fit_time = fit_end - fit_start

  transform_start = time.perf_counter()
  bitstring = processor.transform(text)
  transform_end = time.perf_counter()
  transform_time = transform_end - transform_start

  save_to_bin_start = time.perf_counter()
  processor.save_to_bin(bitstring, f'out/{out_path}.bin')
  save_to_bin_end = time.perf_counter()
  save_to_bin_time = save_to_bin_end - save_to_bin_start

  save_to_txt_start = time.perf_counter()
  processor.save_to_txt(bitstring, f'out/{out_path}.txt')
  save_to_txt_end = time.perf_counter()
  save_to_txt_time = save_to_txt_end - save_to_txt_start

  origin_file_size = os.path.getsize(file_path)
  bin_file_size = os.path.getsize(f'out/{out_path}.bin')
  txt_file_size = os.path.getsize(f'out/{out_path}.txt')

  def to_mb(b):
    return b / (1024 * 1024)

  compression_ratio = (bin_file_size / origin_file_size) * 100
  compression_ratio_txt = (txt_file_size / origin_file_size) * 100

  print()
  print('┌──────────────────────────────────────────┐')
  print('│          Huffman Compression Summary     │')
  print('├──────────────────────────────────────────┤')
  print(f'│  {"Original":20s}  {to_mb(origin_file_size):>10.4f} MB     │')
  print(f'│  {"Compressed (bin)":20s}  {to_mb(bin_file_size):>10.4f} MB     │')
  print(f'│  {"Compressed (txt)":20s}  {to_mb(txt_file_size):>10.4f} MB     │')
  print('├──────────────────────────────────────────┤')
  print(f'│  {"Ratio (bin)":20s}  {compression_ratio:>10.2f} %      │')
  print(f'│  {"Ratio (txt)":20s}  {compression_ratio_txt:>10.2f} %      │')
  print('├──────────────────────────────────────────┤')
  print(f'│  {"Fit time":20s}  {fit_time:>10.4f} s      │')
  print(f'│  {"Transform time":20s}  {transform_time:>10.4f} s      │')
  print(f'│  {"Save to bin time":20s}  {save_to_bin_time:>10.4f} s      │')
  print(f'│  {"Save to txt time":20s}  {save_to_txt_time:>10.4f} s      │')
  print('└──────────────────────────────────────────┘')


if __name__ == '__main__':
  main()
