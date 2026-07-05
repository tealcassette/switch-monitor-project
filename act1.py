switch_value = 45

def show_bits(number):
    return bin(number)[2:]

print("SMART SWITCH BIT MONITOR: ")
print(f"Binary Form: {show_bits(switch_value)}")

binary_value = show_bits(switch_value)
set_bits = binary_value.count("1")
zero_bits = binary_value.count("0")

print("Set Bits and Zero Bits: ")
print("Set bits (ON switches):", set_bits)
print("Zero bits (OFF switches):", zero_bits)

count = 0
temp = switch_value

while temp > 0:
    if temp & 1:
        count += 1
    temp >>= 1

print("Counting set bits: ")
print(f"# of ON switches: {count}")

position = 1
temp = switch_value

while temp > 0:
    if temp & 1:
        break
    position += 1
    temp >>= 1

print("The first set bit: ")
print("First ON switch is at position:", position)

print("Building a bit mask: ")

for i in range(6):
    mask = 1 << i
    print(f"""
          Bit {i} 
          Mask: {mask}
          Binary: {show_bits(mask)}""")

switch_names = [
    "Living Room Light",
    "Fan",
    "Air Conditioner",
    "Door Lock",
    "Garden Light",
    "Security Camera"
]

print("Check if the nth bit is set: ")

for i in range(6):
    mask = 1 << i

    if switch_value & mask:
        print(f"Bit {i}-{switch_names[i]} is ON")
    else:
        print(f"Bit {i}-{switch_names[i]} is OFF")

print("Summary: ")
print(f"Switch value: {switch_value}")
print(f"Binary Form: {show_bits(switch_value)}")
print("Set bits (ON switches):", set_bits)
print("Zero bits (OFF switches):", zero_bits)
print(f"# of ON switches: {count}")
print("First ON switch is at position:", position)