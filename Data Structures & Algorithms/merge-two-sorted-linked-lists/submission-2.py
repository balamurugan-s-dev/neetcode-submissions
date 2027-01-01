# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, ptr1: Optional[ListNode], ptr2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        out = dummy

        # ptr1 = list1
        # ptr2 = list2

        while ptr1 and ptr2:
            if ptr1.val < ptr2.val:
                out.next = ptr1
                ptr1 = ptr1.next
            else:
                out.next = ptr2
                ptr2 = ptr2.next
            out = out.next
        
        if ptr1:
            out.next = ptr1
        if ptr2:
            out.next = ptr2

        return dummy.next