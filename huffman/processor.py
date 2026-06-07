import heapq
from typing import Optional, Dict
from dataclasses import dataclass, field
from collections import Counter


@dataclass(order=True)
class Node:
  freq: int
  count: int
  char: Optional[str] = field(compare=False)
  left: Optional['Node'] = field(default=None, compare=False)
  right: Optional['Node'] = field(default=None, compare=False)


class HuffmanProcessor:
  def __init__(self):
    self._root: Optional[Node] = None
    self._counter: int = 0
    self.codes: Dict[str, str] = {}

  def _get_unique_count(self) -> int:
    self._counter += 1
    return self._counter

  def _build_codes(self, node: Optional[Node], current_code: str) -> None:
    if node is None:
      return

    if node.char is not None:
      self.codes[node.char] = current_code
      return

    self._build_codes(node.left, current_code + '0')
    self._build_codes(node.right, current_code + '1')

  def fit(self, text: str) -> None:
    if not text:
      raise ValueError('Input cannot be empty.')

    self.codes.clear()
    self._root = None
    self._counter = 0

    freq_map = Counter(text)

    if len(freq_map) == 1:
      char = list(freq_map.keys())[0]
      self.codes[char] = '0'
      self._root = Node(freq=freq_map[char], count=self._get_unique_count(), char=char)
      return

    heap = []
    for char, freq in freq_map.items():
      heapq.heappush(heap, Node(freq=freq, count=self._get_unique_count(), char=char))

    while len(heap) > 1:
      left = heapq.heappop(heap)
      right = heapq.heappop(heap)

      merged_freq = left.freq + right.freq
      merged_node = Node(
        freq=merged_freq,
        count=self._get_unique_count(),
        char=None,
        left=left,
        right=right,
      )
      heapq.heappush(heap, merged_node)

    self._root = heapq.heappop(heap)
    self._build_codes(self._root, '')

  def transform(self, text: str) -> str:
    if not self.codes:
      raise RuntimeError('Fit model first by calling fit() method.')

    try:
      return ''.join(self.codes[char] for char in text)
    except KeyError as e:
      raise ValueError(f'Character {e} is not present in fitted model.')

  def fit_transform(self, text: str) -> str:
    self.fit(text)
    return self.transform(text)

  def inverse_transform(self, bitstring: str) -> str:
    if not self._root:
      raise RuntimeError('Fit model first by calling fit() method')

    if self._root.left is None and self._root.right is None:
      return self._root.char * len(bitstring)

    result = []
    current_node = self._root

    for bit in bitstring:
      current_node = current_node.left if bit == '0' else current_node.right

      if current_node.left is None and current_node.right is None:
        result.append(current_node.char)
        current_node = self._root

    return ''.join(result)

  def save_to_bin(self, bitstring: str, output_path: str) -> None:
    extra_padding = 8 - (len(bitstring) % 8)
    if extra_padding == 8:
      extra_padding = 0

    padding_info = f'{extra_padding:08b}'
    padded_bitstring = padding_info + bitstring + ('0' * extra_padding)

    byte_array = bytearray()
    for i in range(0, len(padded_bitstring), 8):
      byte = int(padded_bitstring[i : i + 8], 2)
      byte_array.append(byte)

    with open(output_path, 'wb') as f:
      f.write(byte_array)

  def load_bin(self, file_path: str) -> str:
    with open(file_path, 'rb') as f:
      byte_array = f.read()

    bitstring = ''
    for byte in byte_array:
      bitstring += f'{byte:08b}'

    padding_info = int(bitstring[:8], 2)
    if padding_info > 0:
      actual_bitstring = bitstring[8:-padding_info]
    else:
      actual_bitstring = bitstring[8:]

    return actual_bitstring

  def save_to_txt(self, bitstring: str, output_path: str) -> None:
    extra_padding = 8 - (len(bitstring) % 8)
    if extra_padding == 8:
      extra_padding = 0

    padding_info = f'{extra_padding:08b}'
    padded_bitstring = padding_info + bitstring + ('0' * extra_padding)

    with open(output_path, 'w', encoding='utf-8') as f:
      f.write(padded_bitstring)
