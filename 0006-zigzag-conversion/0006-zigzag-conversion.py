class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """

        if numRows == 1:
            return s

        output = ""
        length_s = len(s)
        key = 2 * (numRows - 1)
        for pos in range(numRows):
            mid = key - 2 * pos
            for idx in range(pos, length_s, key):
                output += s[idx] if (mid == 0 or mid == key) or idx + mid >= length_s else s[idx] + s[idx + mid]
        return output