class Solution:
    def romanToInt(self, s: str) -> int:
        # return the number of the roman numeral

        # map out a roman numeral map given
        # managing IV and IX since IIII and VIIII aren't permitted
        roman = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }

        res = 0
        for i in range(len(s)):
            if i+1 < len(s) and roman[s[i]] < roman[s[i+1]]:
                res -= roman[s[i]]
            else:
                res += roman[s[i]]

        return res

        # Time O(n)
        # Space O(1), constant since sizing

