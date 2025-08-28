# Feistel Network

## Binary Operations

### Integer to bits
```py
import binary
num = 170
bits = binary.int_to_bits(num, 8)

print("170 as 8-bit binary:", bits)
print("Back to int:", binary.bits_to_int(bits))
```
    170 as 8-bit binary: 10101010
    Back to int: 170

### Bytes to bits
```py
data = b"AB"
bits = binary.bytes_to_bits(data)
print("AB as bits:", bits)
print("Back to bytes:", binary.bits_to_bytes(bits))
```
    AB as bits: 0100000101000010
    Back to bytes: b'AB'

### XOR
```py
a = "11001100"
b = "10101010"
res = binary.xor_bits(a, b)
print(a, "XOR", b, "result:", res)
```
    11001100 XOR 10101010 result: 01100110

### Rotation
```py
orig = "11110000"
l_rot = binary.left_rotate_bits(orig,2)
r_rot = binary.right_rotate_bits(orig,2)
print("Original: ", orig)
print("Left rot: ", l_rot)
print("Right rot:", r_rot)
```
    Original:  11110000
    Left rot:  11000011
    Right rot: 00111100

### Split bits
```py
bits = "1100110010101010"
left, right = binary.split_bits(bits, 8)
print("Original:", bits)
print("Left:    ", left)
print("Right:           ", right)
```
    Original: 1100110010101010
    Left:     11001100
    Right:            10101010