# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Recursion
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        def dfs(root: ListNode, cur: ListNode) -> ListNode:
            if not cur:
                return root

            root = dfs(root, cur.next)

            if not root:
                return None

            temp = None
            if root == cur or root.next == cur:
                cur.next = None
            else:
                temp = root.next
                root.next = cur
                cur.next = temp 
            
            return temp

        head = dfs(head, head.next)