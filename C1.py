# C1 - Current and Power: functions for I = V / R and P = I^2 * R


def ohms_current(v, r):
    return v / r


def power_dissipated(i, r):
    return i * i * r


current = ohms_current(12, 6)
power = power_dissipated(current, 6)
print("Current =", current, "A")
print("Power =", power, "W")
