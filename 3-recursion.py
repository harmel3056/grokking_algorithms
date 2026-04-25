"""
Recursively searches for `key` inside a nested list structure ("boxes within boxes").

The function performs a depth-first search: each element is inspected once, and
if an element is itself a list, the function recurses into it.

Time complexity is O(n), where n is the total number of items across all boxes.
Space complexity is O(d), where d is the maximum nesting depth.

This is efficient for typical nested data, but extremely deep nesting may cause
a large recursion depth. The space cost is the only real concern here, because every call 
has a stack frame including the local variable, the return address, and bookkeeping
info; so deep nesting increases call-stack usage.
"""

def search_box(box, key):
    for item in box:
        if item == key:
            return True
        if isinstance(item, list):      # if item is another box
            if search_box(item, key):   # recursive check on that box, if successful:
                return True
    
    return False