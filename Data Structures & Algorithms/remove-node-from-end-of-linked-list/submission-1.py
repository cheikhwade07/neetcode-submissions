# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        pointer= head
        nodes = []
        while pointer:
            nodes.append(pointer)
            pointer= pointer.next
        
        index = -n % len(nodes)

        nth_node = nodes[index]
        if nth_node == head:
            head = head.next
        next_node = nth_node.next
        if 0 <= index - 1< len(nodes):
            prev_node = nodes[index-1]
            prev_node.next = next_node
            nth_node = None
        else:
            nth_node = None

        return head
        

        

            

        