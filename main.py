def build_unique_letter_array(full_name: str) -> list[str]:
    seen = set()
    unsorted_array = []

    for char in full_name.upper():
        if char.isalpha() and char not in seen:
            seen.add(char)
            unsorted_array.append(char)

    return unsorted_array


def bubble_sort_letters(arr: list[str]) -> list[str]:
    sorted_array = arr.copy()
    n = len(sorted_array)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_array[j] > sorted_array[j + 1]:
                sorted_array[j], sorted_array[j + 1] = sorted_array[j + 1], sorted_array[j]
                swapped = True
        if not swapped:
            break

    return sorted_array


def main():
    full_name = "REX NICOLA SELLOTE"

    unsorted_letters = build_unique_letter_array(full_name)
    sorted_letters = bubble_sort_letters(unsorted_letters)

    print("Full Name:", full_name)
    print("Unsorted Array (unique letters):", unsorted_letters)
    print("Sorted Array (Bubble Sort):   ", sorted_letters)


if __name__ == "__main__":
    main()