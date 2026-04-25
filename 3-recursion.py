"""
Function uses recursion to find an item (key) that is located inside
a box with many items, including more boxes.
By calling the function again when the key hasn't been found in the first
box, we can effectively search every box even if we don't know how many
boxes deep the sub-boxes run.
"""

def search_box(box, key):
    for item in box:
        if item == key:
            return True
        if isinstance(item, list):      # if item is another box
            if search_box(item, key):   # recursive check on that box, if successful:
                return True
    
    return False