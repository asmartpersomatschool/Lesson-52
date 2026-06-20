#A Python program with five PARTs that applies bit manipulation to solve real algorithmic problems on the number 52 (binary 110100). Students read the binary representation and count its set bits and zero bits, scan through all bit positions to count only the 1s, find the position of the first 1 from the right, generate six precision masks using left shift, and then fire each mask at the number to answer yes-or-no questions about every bit position.
num = 52
binary_str = f"{num:06b}"  
set_bits = binary_str.count('1')
zero_bits = binary_str.count('0')

print("=== PART 1: Bit Counts ===")
print(f"Number: {num} (Binary: {binary_str})")
print(f"Set bits (1s): {set_bits}, Zero bits (0s): {zero_bits}")

print("\n=== PART 2: Scanned Bit Count ===")
scanned_count = 0
temp = num
while temp > 0:
    scanned_count += temp & 1 
    temp >>= 1                 
print(f"Total 1-bits found via scanning: {scanned_count}")

print("\n=== PART 3: Position of First 1 (Right to Left) ===")
position = binary_str[::-1].index('1')
print(f"The first 1 is at bit position index: {position} (the 3rd bit from right, considering 0-index)")

print("\n=== PART 4: Six Precision Masks ===")
masks = [1 << i for i in range(6)]
for idx, mask in enumerate(masks):
    print(f"Mask {idx} ({bin(mask):>8}) -> Decimal {mask}")
print("\n=== PART 5: Firing Masks (Bit Testing) ===")
for i in range(6):
    mask = 1 << i
    is_set = (num & mask) != 0
    print(f"Is bit {i} set? -> {'Yes' if is_set else 'No'}")