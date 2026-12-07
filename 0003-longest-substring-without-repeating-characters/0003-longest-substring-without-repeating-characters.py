class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        if not s:
            return 0
        
        max_length = 0
        temp = s[0]
        for char in s[1:]:
            if char not in temp:
                temp += char
            else:
                max_length = max(len(temp), max_length)
                start = temp.index(char)
                temp = temp[start+1:] + char 
        return max(len(temp), max_length)