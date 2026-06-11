from huffman import HuffmanProcessor
import os
import time


def to_mb(b):
  return b / (1024 * 1024)


def run_benchmark(file_path: str, out_path: str, processor: HuffmanProcessor):
  print(f'\nReading dataset from {file_path}...')
  with open(file_path, 'r', encoding='utf-8') as file:
    text = file.read()

  total_chars = len(text)

  checkpoints = [
    10_000_000,
    50_000_000,
    100_000_000,
    150_000_000,
    200_000_000,
    300_000_000,
    total_chars,
  ]

  W_ORIG = 16
  W_COMP = 18
  W_FIT = 12
  W_TRF = 12
  W_SAVE = 13

  cols = [W_ORIG, W_COMP, W_FIT, W_TRF, W_SAVE]

  def hline(left, mid, right, fill='─'):
    return left + mid.join(fill * (w + 2) for w in cols) + right

  total_inner_width = sum(cols) + 14
  title = 'Progressive Benchmark Summary'

  print(f'\n┌{"─" * total_inner_width}┐')
  print(f'│{title:^{total_inner_width}}│')
  print(hline('├', '┬', '┤'))
  print(
    f'│ {"Original (MB)":>{W_ORIG}} │ {"Compressed (MB)":>{W_COMP}} │ '
    f'{"Fit (s)":>{W_FIT}} │ {"Trf (s)":>{W_TRF}} │ {"Save (s)":>{W_SAVE}} │'
  )
  print(hline('├', '┼', '┤'))
  bin_filename = f'out/{out_path}_bench.bin'

  for size in checkpoints:
    if size > total_chars and size != checkpoints[-1]:
      continue

    subset_text = text[:size]

    t0 = time.perf_counter()
    processor.fit(subset_text)
    t1 = time.perf_counter()
    fit_time = t1 - t0

    t2 = time.perf_counter()
    bitstring = processor.transform(subset_text)
    t3 = time.perf_counter()
    trf_time = t3 - t2

    t4 = time.perf_counter()
    processor.save_to_bin(bitstring, bin_filename)
    t5 = time.perf_counter()
    bin_save_time = t5 - t4

    origin_size = len(subset_text.encode('utf-8'))
    bin_size = os.path.getsize(bin_filename)

    origin_size_mb = to_mb(origin_size)
    bin_size_mb = to_mb(bin_size)

    print(
      f'│ {origin_size_mb:>{W_ORIG}.4f} │ {bin_size_mb:>{W_COMP}.4f} │ '
      f'{fit_time:>{W_FIT}.4f} │ {trf_time:>{W_TRF}.4f} │ {bin_save_time:>{W_SAVE}.4f} │'  # noqa: E501
    )

  print(hline('└', '┴', '┘'))

  if os.path.exists(bin_filename):
    os.remove(bin_filename)


def run_normal(file_path: str, out_path: str, processor: HuffmanProcessor):
  with open(file_path, 'r', encoding='utf-8') as file:
    text = file.read()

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

  compression_ratio = (bin_file_size / origin_file_size) * 100
  compression_ratio_txt = (txt_file_size / origin_file_size) * 100

  print()
  print('┌──────────────────────────────────────────┐')
  print('│        Huffman Compression Summary       │')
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


def main():
  print('=== Huffman Compression CLI ===')
  print('1. Full File Compression (Normal)')
  print('2. Progressive Benchmark (Report Evaluation)')
  choice = input('Select mode (1/2): ')

  file_path = input('\nFile path: ')
  out_path = input('Output filename (without extension): ')

  os.makedirs('out', exist_ok=True)

  processor = HuffmanProcessor()

  if choice == '2':
    run_benchmark(file_path, out_path, processor)
  else:
    run_normal(file_path, out_path, processor)


if __name__ == '__main__':
  main()
