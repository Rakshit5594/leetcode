class Solution:
    def isPalindrome(self, x: int) -> bool:
        string = str(x)
        list = []
        for i in string:
            list.append(i)
        list2 = list.reverse()
        string2 = "".join(list)

        if string == string2:
            return True
        return False        