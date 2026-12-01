class Solution:
    def isHappy(self, n: int) -> bool:
        # return the sum of the squares of its digits
        
        # each digit turns into a single char
        # then i square each, then add. 

        # str(n) to make that a list of chars, then int(char)
        # track duplicates with a set

        seen = set() 

        while n not in seen and n != 1:
            seen.add(n)
            n_sum = 0
            for c in str(n):
                n_sum += (int(c) ** 2)
            
            n = n_sum

        return n == 1

        # Space O(logn) for set
        # Time O() for str(n) creation

        