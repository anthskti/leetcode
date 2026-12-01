class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # return the shortest substring from s containing every letter in t
        # since we're looking for substrings, sliding window approach

        # brute force: check every letter and every possible substring O(n^2)

        # something that becomes apparent: always starts and ends with letters from t
        # we can read until reach some char from left
        # we can have a O(26) space
        
        # for every letter in t, we can check if a substring is valid.

        # if invalid string, move right
        # if valid string, move left


        if len(s) < len(t):
            return ""
        
        index = [-1,-1]
        min_length = float("inf")
        count_t = {}
        count_s = {}
        
        # initalize counter
        for i in range(len(t)):
            count_t[t[i]] = count_t.get(t[i], 0) + 1
           
        have, need = 0, len(count_t)

        l = 0
        for r in range(len(s)):
            count_s[s[r]] = count_s.get(s[r], 0) + 1
            
            if s[r] in count_t and count_s[s[r]] == count_t[s[r]]:
                have += 1
            
            while have == need:
                # we know its valid, so we have to check
                if r-l+1 < min_length:
                    min_length = r-l+1
                    index[0], index[1] = l, r+1

                count_s[s[l]] -= 1
                if s[l] in count_t and count_s[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1
        
        if min_length == float("inf"):
            return ""
                
        return s[index[0]:index[1]] 

    # Time O(len(s) + len(t))
    # Space O(len(t) dinstinct chars)

