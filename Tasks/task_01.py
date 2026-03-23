from typing import List
from collections import Counter


def topkfrequent(nums: List[int], k: int) -> List[int]:

    counts = Counter(nums)
    unique_numbers = list(counts.keys())
    unique_numbers.sort(key=lambda x: (-counts[x], x))

    return unique_numbers[:k]

if __name__ == "__main__":
    top_freq_nums ,  nums= [1, 1, 1, 2, 2, 3], 2
    print(f"{topkfrequent(top_freq_nums, nums)}")