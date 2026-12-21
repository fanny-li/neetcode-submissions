# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        
        node = head.next
        dq = deque()

        while node:
            dq.append(node)
            node = node.next
        
        tail = head
        while dq:
            tail.next = dq.pop()
            tail = tail.next
            if dq:
                tail.next = dq.popleft()
                tail = tail.next
        tail.next = None

                        

