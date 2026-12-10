import re

path = "/storage/emulated/0/Download/python_class_question.html"

with open(path, "r", encoding="utf-8") as file:
    html = file.read()

cells = re.findall(r"<td>(.*?)</td>", html, flags=re.IGNORECASE | re.DOTALL)
print("Number of cells found:", len(cells))
print("First color row:", cells[1])
import re
from collections import Counter

path = "/storage/emulated/0/Download/python_class_question.html"

with open(path, "r", encoding="utf-8") as file:
    html = file.read()

cells = re.findall(r"<td>(.*?)</td>", html, flags=re.IGNORECASE | re.DOTALL)

all_colors = []

# Cells at index 1, 3, 5, 7, 9 are the color lists for Monday through Friday
for i in range(1, len(cells), 2):
    row_colors = cells[i].split(",")
    for color in row_colors:
        cleaned = color.strip().upper()
        if cleaned:
            all_colors.append(cleaned)

counts = Counter(all_colors)

print("Total colors worn across the week:", len(all_colors))
print("\nColor counts:")
for color, count in counts.most_common():
    print(f"  {color}: {count}")
    import statistics

# Values = list of how many times each color appeared (e.g., [30, 16, 10, ...])
freq_values = list(counts.values())

mean_freq = statistics.mean(freq_values)
median_freq = statistics.median(freq_values)
variance_freq = statistics.variance(freq_values)

red_count = counts.get("RED", 0)
prob_red = red_count / len(all_colors)

print("\n--- Stats on Color Frequencies ---")
print("1. Mean frequency:", round(mean_freq, 2))
print("3. Median frequency:", median_freq)
print("4. Bonus - Variance of frequencies:", round(variance_freq, 2))
print(f"5. Bonus - Probability of RED: {red_count}/{len(all_colors)} = {prob_red:.4f}")
import ssl
from urllib.parse import urlparse, unquote
import pg8000.native

DATABASE_URL = 
"YOUR_NEON_CONNECTION_STRING_HERE"

parsed = urlparse(DATABASE_URL)

conn = pg8000.native.Connection(
    user=unquote(parsed.username),
    password=unquote(parsed.password),
    host=parsed.hostname,
    port=parsed.port or 5432,
    database=parsed.path.lstrip("/"),
    ssl_context=ssl.create_default_context()
)

conn.run("""
    CREATE TABLE IF NOT EXISTS color_frequencies (
        id SERIAL PRIMARY KEY,
        color VARCHAR(50) UNIQUE NOT NULL,
        frequency INTEGER NOT NULL
    );
""")

for color, freq in counts.items():
    conn.run("""
        INSERT INTO color_frequencies (color, frequency)
        VALUES (:color, :freq)
        ON CONFLICT (color)
        DO UPDATE SET frequency = EXCLUDED.frequency;
    """, color=color, freq=freq)

rows = conn.run("SELECT color, frequency FROM color_frequencies ORDER BY frequency DESC;")
print("\n--- Saved in PostgreSQL ---")
for row in rows:
    print(f"{row[0]}: {row[1]}")

conn.close()
def recursive_search(numbers, target, index=0):
    # Base case 1: reached the end of the list without finding target
    if index >= len(numbers):
        return -1

    # Base case 2: found the target number
    if numbers[index] == target:
        return index

    # Recursive step: check the next position in the list
    return recursive_search(numbers, target, index + 1)


sample_numbers = [14, 27, 3, 89, 42, 19, 73, 5, 61]
user_input = int(input("\n7. Enter a number to search for: "))

position = recursive_search(sample_numbers, user_input)

if position != -1:
    print(f"Found {user_input} at index {position}!")
else:
    print(f"{user_input} was not found in the list.")
import random

# Pick a random '0' or '1' four times and join them into a 4-character string
binary_str = "".join(random.choice(["0", "1"]) for _ in range(4))

# Convert the base-2 (binary) string into a base-10 (decimal) integer
base_10_value = int(binary_str, 2)

print("\n--- Question 8 ---")
print("Random 4-bit binary number:", binary_str)
print("Converted to base 10:", base_10_value)
a, b = 0, 1
fib_sum = 0

for _ in range(50):
    fib_sum += a
    a, b = b, a + b

print("\n--- Question 9 ---")
print("Sum of the first 50 Fibonacci numbers:", fib_sum