# A4 - Logic Gates: prints AND, OR and XOR output for two bits A and B

a = int(input("Enter A: "))
b = int(input("Enter B: "))

if (a != 0 and a != 1) or (b != 0 and b != 1):
    print("Bits must be 0 or 1")
else:
    # AND: 1 only when both are 1
    if a == 1 and b == 1:
        and_out = 1
    else:
        and_out = 0
    # OR: 1 when at least one is 1
    if a == 1 or b == 1:
        or_out = 1
    else:
        or_out = 0
    # XOR: 1 when inputs are different
    if a != b:
        xor_out = 1
    else:
        xor_out = 0
    print("AND =", and_out)
    print("OR =", or_out)
    print("XOR =", xor_out)
