import time
import random
import string

def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m
    length = 0  # length of the previous longest prefix suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_string_match(text, pattern):
    n = len(text)
    m = len(pattern)
    result = []
    lps = compute_lps(pattern)

    i = 0  # index for text
    j = 0  # index for pattern

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            result.append(i - j)
            j = lps[j - 1]  # continue searching
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return result

if __name__ == "__main__":
    text = input("Enter the text string: ")
    pattern = input("Enter the pattern string: ")

    # Measure ONLY the algorithm execution time
    start_time = time.perf_counter()
    matches = kmp_string_match(text, pattern)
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

#     print("KMP String Matching - Empirical Analysis\n")

#     for n in text_sizes:
#         total_time = 0.0
#         pattern = generate_random_string(pattern_length)

#         for _ in range(runs_per_test):
#             text = generate_random_string(n)

#             start_time = time.perf_counter()
#             kmp_string_match(text, pattern)
#             end_time = time.perf_counter()

#             total_time += (end_time - start_time)

#         average_time = total_time / runs_per_test

#         print(f"Text Length: {n}")
#         print(f"Pattern Length: {pattern_length}")
#         print(f"Average Execution Time: {average_time:.6f} seconds")
#         print("-" * 50)
