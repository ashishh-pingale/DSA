class Solution(object):
    def getDecimalValue(self, head):
        num = 0
        temp = head

        while temp:
            num = num * 2 + temp.val
            temp = temp.next

        return num