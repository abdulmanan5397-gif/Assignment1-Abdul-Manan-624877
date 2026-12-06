# C3 - Decimal to Binary: converts a positive number to binary by repeated
# division by 2 (bin() not used)
def decimal_to_binary(n):
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary   # new bit goes on the left
        n = n // 2
    return binary
print("decimal_to_binary(10) ->", decimal_to_binary(10))
print("decimal_to_binary(25) ->", decimal_to_binary(25))
