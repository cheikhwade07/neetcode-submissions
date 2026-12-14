# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow= head
        fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow= slow.next
        
        def inverselinkedlist(node):
            if not node:  # Handle empty list
                return None
            l = node
            node = node.next
            l.next = None
            while node:
                r = node.next 
                node.next = l 
                l = node
                node = r

            return l

            
       
        fast = inverselinkedlist(slow.next)
        slow.next = None


        slow = head
        while fast and slow: 
            temp = slow.next
            slow.next = fast
            fast = fast.next
            slow.next.next = temp
            slow = temp

        






            
        
        