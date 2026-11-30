"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dict1 = {None: None}
        curr = head

        while curr:
            copy = Node(curr.val)
            dict1[curr] = copy
            curr = curr.next
        
        for old, new in dict1.items():
            if old is None:              # skip the {None: None} helper entry
                continue
            new.next = dict1[old.next]
            new.random = dict1[old.random]
        return dict1[head]
