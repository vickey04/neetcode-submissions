# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        curr = dummy = ListNode()
        carry = 0
        while l1 or l2 or carry:
            left = l1.val if l1 else 0
            right = l2.val if l2 else 0

            resVal = left + right + carry
            carry = resVal // 10
            resVal = resVal % 10
            curr.next = ListNode(resVal)

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            curr = curr.next

        return dummy.next
