"""
Checking if String is Prefix of array

"""
class Solution:
    def isPrefixString(self, s, words):
        prefix = ""

        for word in words:
            prefix += word

            if prefix == s:
                return True

            if len(prefix) > len(s):
                return False

        return False

"""
Time Complexity: O(n)
Space Complexity: O(1)

"""
        