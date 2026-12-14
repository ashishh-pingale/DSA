class Solution(object):
    def partition(self, head, x):
        small = ListNode(0)
        large = ListNode(0)

        smallTail = small
        largeTail = large

        curr = head

        while curr:

            if curr.val < x:
                smallTail.next = curr
                smallTail = smallTail.next

            else:
                largeTail.next = curr
                largeTail = largeTail.next

            curr = curr.next

        largeTail.next = None

        smallTail.next = large.next

        return small.next
            