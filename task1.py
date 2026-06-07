def find_min_max(arr):
    if len(arr) == 1:
        return (arr[0], arr[0])
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    return (min(left_min, right_min), max(left_max, right_max))


if __name__ == "__main__":
    test_array = [3, 1, 7, 9, 2, 5, 8, 4, 6]
    result = find_min_max(test_array)
    print(f"Array: {test_array}")
    print(f"Min: {result[0]}, Max: {result[1]}")
