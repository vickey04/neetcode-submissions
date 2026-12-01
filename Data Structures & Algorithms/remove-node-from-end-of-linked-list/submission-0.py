# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None
        
        size = 0
        temp = head
        while temp:
            size += 1
            temp = temp.next
        
        if n > size:
            return head
        
        removeIndex = size - n

        if removeIndex == 0:
            return head.next
        
        cur = head
        i = 1
        while cur:
            if i == removeIndex:
                cur.next = cur.next.next
                break
            cur = cur.next
            i += 1
        return head