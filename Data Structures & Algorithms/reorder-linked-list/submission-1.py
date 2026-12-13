# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        pointer = head 
        nodes = []
        while pointer:
            nodes.append(pointer)
            pointer = pointer.next
        l = 1
        r = len(nodes) - 1
        start_right = True
        while l <= r:
            if start_right:
                head.next = nodes[r]
                head= head.next
                r -= 1 
            else:
                head.next = nodes[l]
                head= head.next
                l += 1
            start_right = not start_right
        head.next = None
        return None
        



        

            
            
            
    
        
        
        



        




        