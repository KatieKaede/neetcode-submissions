class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # this will get reset on each check, it manages our set
        left = 0

        # sets are meant to hold unique values, this holds are substrings
        char_set = set()

        max_length = 0
        
        # right will actually index through the string
        for right in range(len(s)):
            if s[right] not in char_set:
                char_set.add(s[right])
                max_length = max(max_length, right - left + 1)

            else:
                while s[right] in char_set:
                    char_set.remove(s[left])
                    left += 1
                char_set.add(s[right])

        return max_length

