import matplotlib.pyplot as plt

# ---------- Helper function ----------
def rotate_number(n):
    """Move the last digit of n to the front"""
    s = str(n)
    if len(s) == 1:
        return n
    return int(s[-1] + s[:-1])

# ---------- Generate sequence ----------
def collatz_rotate_sequence(n0, steps=100):
    """Generate the Collatz-like '3x + rotate' sequence"""
    sequence = [n0]
    n = n0
    for _ in range(steps-1):
        if n % 2 == 0:
            n = n // 2
        else:
            n = rotate_number(3 * n + 1)
        sequence.append(n)
    return sequence

# ---------- Example usage ----------
start_number = 17
steps = 100
seq = collatz_rotate_sequence(start_number, steps)

# Print sequence
print(f"Sequence starting at {start_number}:")
print(seq)

# ---------- Plotting ----------
plt.figure(figsize=(12, 6))
plt.plot(seq, marker='o', linestyle='-', markersize=4)
plt.title(f"'3x + Rotate' Sequence starting at {start_number}")
plt.xlabel("Step")
plt.ylabel("Value")
plt.grid(True)
plt.show()