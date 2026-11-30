# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        c = 0

        while l1 or l2:
            if l1:
                num1 = l1.val
                l1 = l1.next
            else:
                num1 =0
            if l2:
                num2 = l2.val
                l2 = l2.next
            else:
                num2 =0
            total = num1 + num2 + c
            v = total % 10
            c = total // 10
            new = ListNode(v)
            curr.next = new
            curr = new
    
            
        if c:
            new = ListNode(c)
            curr.next = new
            new = curr
        return dummy.next

             
