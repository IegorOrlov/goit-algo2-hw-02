import random


def get_random_array() -> list[int]:
    size = random.randint(0, 100)
    return [random.randint(-100, 100) for _ in range(size)]


def find_min_max(arr: list[int], start: int, end: int) -> tuple[int, int] | None:
    length = end - start + 1

    if length == 0:
        return None

    if length == 1:
        return arr[start], arr[end]

    if length == 2:
        if arr[start] <= arr[end]:
            return arr[start], arr[end]
        else:
            return arr[end], arr[start]

    half_length = length // 2

    min_max_left = find_min_max(arr, start, start + half_length - 1)
    min_max_right = find_min_max(arr, start + half_length, end)

    return min(min_max_left[0], min_max_right[0]), max(min_max_left[1], min_max_right[1])


def main():
    arr = get_random_array()
    print(f"Minimum and maximum: {find_min_max(arr, 0, len(arr)-1)}")
    print("an array is: ", arr)
    return


if __name__ == "__main__":
    main()
