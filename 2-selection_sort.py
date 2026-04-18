"""
Basic selection sort algo to sort an array from smallest to largest

Uses a helper function to find the smallest value in an array,
then pops that value out of a copied array and attaches it to a new list

This is a non-canonical approach to selection sort, which mutates the list
in place and swaps the values around. Both have the same O(n²) however,
and this version offers clarity via separation of concerns with its helper
function.
"""

def find_smallest(arr):
# helper that finds the smallest value in an array and returns its index point
    smallest = arr[0]       # stores the smallest value
    smallest_index = 0      # stores the smallest index of the smallest value

    for i in range(1, len(arr)):
        if arr[i] < smallest:   # if value at arr[i] smaller than current smallest
            smallest = arr[i]
            smallest_index = i

    return smallest_index

def selectionSort(arr):
# creates a new, sorted array based on a copy of the array (because we're mutating)
    newArr = []
    copiedArr = list(arr)   # copy array before mutating

    for i in range(len(copiedArr)):    # 0 - (len - 1)
        smallest = find_smallest(copiedArr)    # use helper to find smallest
        newArr.append(copiedArr.pop(smallest))
        # pop removes element from a list and returns it, in this case to be appended to our new list
    
    return newArr


if __name__ == '__main__':
    print(selectionSort([1, 200, 91, 54, 23, 88, 666])) # [1, 23, 54, 88, 91, 200, 666]