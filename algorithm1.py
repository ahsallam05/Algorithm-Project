import time
import random
import string

def naive_string_match(text, pattern):
    n = len(text)
    m = len(pattern)
    result = []

    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1

        if j == m:
            result.append(i)

    return result

if __name__ == "__main__":
    text = input("Enter the text string: ")
    pattern = input("Enter the pattern string: ")

    # Measure ONLY the algorithm execution time
    start_time = time.perf_counter()
    matches = naive_string_match(text, pattern)
    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print("\nOutput:")
    print("Matching indices:", matches)
    print("Algorithm execution time:", execution_time, "seconds")


# Empirical Analysis

# def generate_random_string(length):
#     return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

# if __name__ == "__main__":
#     text_sizes = [1000, 5000, 10000, 20000, 50000]
#     pattern_length = 10
#     runs_per_test = 5

#     print("Naive String Matching - Empirical Analysis\n")

#     for n in text_sizes:
#         total_time = 0.0
#         pattern = generate_random_string(pattern_length)

#         for _ in range(runs_per_test):
#             text = generate_random_string(n)

#             start_time = time.perf_counter()
#             naive_string_match(text, pattern)
#             end_time = time.perf_counter()

#             total_time += (end_time - start_time)

#         average_time = total_time / runs_per_test

#         print(f"Text Length: {n}")
#         print(f"Pattern Length: {pattern_length}")
#         print(f"Average Execution Time: {average_time:.6f} seconds")
#         print("-" * 50)

