# AI-Suggested Implementation
from typing import List, Dict, Any

def sort_dicts_by_key(items: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    Sorts a list of dictionaries by the specified key.
    Efficient implementation using Python's built-in sorted() function.
    """
    try:
        return sorted(items, key=lambda d: d.get(key, None), reverse=reverse)
    except TypeError:
        # In case of incomparable types, convert to string for safety
        return sorted(items, key=lambda d: str(d.get(key, "")), reverse=reverse)

# Example test
if __name__ == "__main__":
    data = [
        {"name": "Annah", "age": 25},
        {"name": "Brian", "age": 22},
        {"name": "Carla", "age": 30}
    ]
    print("AI Suggested Sort:", sort_dicts_by_key(data, "age"))

# Manual Implementation
def manual_sort_dicts(items: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    Sorts a list of dictionaries by key using bubble sort (manual method).
    Much slower for large datasets.
    """
    arr = items[:]  # Copy to avoid changing original list
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if reverse:
                condition = arr[j].get(key, 0) < arr[j+1].get(key, 0)
            else:
                condition = arr[j].get(key, 0) > arr[j+1].get(key, 0)
            if condition:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

if __name__ == "__main__":
    data = [
        {"name": "Annah", "age": 25},
        {"name": "Brian", "age": 22},
        {"name": "Carla", "age": 30}
    ]
    print("Manual Sort:", manual_sort_dicts(data, "age"))

import time

if __name__ == "__main__":
    data = [
        {"name": "Annah", "age": 25},
        {"name": "Brian", "age": 22},
        {"name": "Carla", "age": 30},
        {"name": "David", "age": 28},
        {"name": "Eve", "age": 26}
    ]

    # AI method timing
    start = time.time()
    ai_sorted = sort_dicts_by_key(data, "age")
    ai_time = time.time() - start

    # Manual method timing
    start = time.time()
    manual_sorted = manual_sort_dicts(data, "age")
    manual_time = time.time() - start

    print("\nAI Sorted Result:", ai_sorted)
    print("Manual Sorted Result:", manual_sorted)
    print(f"\nAI sort time: {ai_time:.6f}s")
    print(f"Manual sort time: {manual_time:.6f}s")
