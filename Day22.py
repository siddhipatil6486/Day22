def first_element_to_repeat_k_times(arr, k):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
    for num in arr:
        if freq[num] == k:
            return num
    return -1


# Test cases
test_cases = [
    
    ([2, 3, 4, 2, 2, 5, 5], 2),
    ([1, 1, 1, 1], 1),
    ([10], 1),
    ([6, 6, 6, 6, 7, 7, 8, 8, 8], 3),
]


for arr, k in test_cases:
    print(first_element_to_repeat_k_times(arr, k))
