"""Implementări educaționale ale algoritmilor de sortare."""


def merge_sort(values: list[int]) -> list[int]:
    """Sortează valorile prin interclasarea recursivă a sublistelor."""
    if len(values) < 2:
        return values.copy()

    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    result: list[int] = []
    left_index = right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result


def quick_sort(values: list[int]) -> list[int]:
    """Sortează valorile prin partiționare în jurul unui pivot."""
    result = values.copy()

    def sort_range(low: int, high: int) -> None:
        left, right = low, high
        pivot = result[(low + high) // 2]

        while left <= right:
            while result[left] < pivot:
                left += 1
            while result[right] > pivot:
                right -= 1
            if left <= right:
                result[left], result[right] = result[right], result[left]
                left += 1
                right -= 1

        if low < right:
            sort_range(low, right)
        if left < high:
            sort_range(left, high)

    if result:
        sort_range(0, len(result) - 1)
    return result


def insertion_sort(values: list[int]) -> list[int]:
    """Sortează valorile prin inserarea fiecăreia la poziția potrivită."""
    result = values.copy()
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result


def selection_sort(values: list[int]) -> list[int]:
    """Sortează valorile selectând minimul pentru fiecare poziție."""
    result = values.copy()
    for index in range(len(result)):
        minimum_index = index
        for candidate in range(index + 1, len(result)):
            if result[candidate] < result[minimum_index]:
                minimum_index = candidate
        result[index], result[minimum_index] = (
            result[minimum_index],
            result[index],
        )
    return result


def counting_sort(values: list[int]) -> list[int]:
    """Sortează numere întregi, inclusiv valori negative, prin numărare."""
    if not values:
        return []

    minimum, maximum = min(values), max(values)
    counts = [0] * (maximum - minimum + 1)
    for value in values:
        counts[value - minimum] += 1

    result: list[int] = []
    for offset, count in enumerate(counts):
        result.extend([offset + minimum] * count)
    return result


def bucket_sort(values: list[int | float]) -> list[int | float]:
    """Sortează numere prin distribuirea lor în compartimente."""
    if len(values) < 2:
        return values.copy()

    minimum, maximum = min(values), max(values)
    if minimum == maximum:
        return values.copy()

    buckets: list[list[int | float]] = [[] for _ in values]
    span = maximum - minimum
    for value in values:
        bucket_index = int((value - minimum) * len(buckets) / span)
        bucket_index = min(bucket_index, len(buckets) - 1)
        bucket = buckets[bucket_index]
        position = len(bucket)
        bucket.append(value)
        while position > 0 and bucket[position - 1] > value:
            bucket[position] = bucket[position - 1]
            position -= 1
        bucket[position] = value

    return [value for bucket in buckets for value in bucket]


def _radix_sort_non_negative(values: list[int]) -> list[int]:
    if not values:
        return []

    result = values.copy()
    exponent = 1
    maximum = max(result)
    while maximum // exponent > 0:
        counts = [0] * 10
        output = [0] * len(result)

        for value in result:
            digit = (value // exponent) % 10
            counts[digit] += 1
        for digit in range(1, 10):
            counts[digit] += counts[digit - 1]
        for value in reversed(result):
            digit = (value // exponent) % 10
            counts[digit] -= 1
            output[counts[digit]] = value

        result = output
        exponent *= 10
    return result


def radix_sort(values: list[int]) -> list[int]:
    """Sortează numere întregi după cifre, inclusiv valori negative."""
    negative = [-value for value in values if value < 0]
    non_negative = [value for value in values if value >= 0]
    sorted_negative = _radix_sort_non_negative(negative)
    return [-value for value in reversed(sorted_negative)] + _radix_sort_non_negative(
        non_negative
    )


def heap_sort(values: list[int]) -> list[int]:
    """Sortează valorile construind și extrăgând dintr-un max-heap."""
    result = values.copy()
    size = len(result)

    def sift_down(root: int, heap_size: int) -> None:
        while 2 * root + 1 < heap_size:
            child = 2 * root + 1
            if child + 1 < heap_size and result[child] < result[child + 1]:
                child += 1
            if result[root] >= result[child]:
                return
            result[root], result[child] = result[child], result[root]
            root = child

    for root in range(size // 2 - 1, -1, -1):
        sift_down(root, size)
    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        sift_down(0, end)
    return result


class _TreeNode:
    __slots__ = ("value", "count", "left", "right")

    def __init__(self, value: int) -> None:
        self.value = value
        self.count = 1
        self.left: _TreeNode | None = None
        self.right: _TreeNode | None = None


def tree_sort(values: list[int]) -> list[int]:
    """Sortează valorile prin inserarea și parcurgerea unui arbore binar."""
    if not values:
        return []

    root = _TreeNode(values[0])
    for value in values[1:]:
        current = root
        while True:
            if value == current.value:
                current.count += 1
                break
            if value < current.value:
                if current.left is None:
                    current.left = _TreeNode(value)
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = _TreeNode(value)
                    break
                current = current.right

    result: list[int] = []
    stack: list[_TreeNode] = []
    current: _TreeNode | None = root
    while current is not None or stack:
        while current is not None:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.extend([current.value] * current.count)
        current = current.right
    return result
