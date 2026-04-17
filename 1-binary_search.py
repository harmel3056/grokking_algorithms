"""
Basic binary search function
Returns the position of the item within the array/list
"""

def binary_search(arr, item):
    low = 0
    high = len(arr) - 1     # takes length of the array -1 to account for 0 start point

    while low <= high:
        mid = (low + high) // 2     # "//" is FLOOR division, it rounds whole number down
        guess = arr[mid]
        if guess == item:
            return mid
        elif guess > item:
            high = mid - 1
        else:
            low = mid + 1
    return None                     # the item doesn't exist


if __name__ == "__main__":
    arr = [1, 3, 5, 7, 9]

    print(binary_search(arr, 9))    # => 4
    print(binary_search(arr, -1))   # => None


"""
Suppose you have a sorted list of 128 names, and you're searching through it using a
binary search. The max number of steps it would take to calculate is 7.
If you doubled that list, the max number of steps becomes 8.
This is O(log n) time, the number of steps to reach our goal is lightweight because it
takes such large chunks out with each step
"""
