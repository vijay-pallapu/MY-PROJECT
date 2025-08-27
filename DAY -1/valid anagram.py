class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        set_s = set(s)
        set_t = set(t)
        if set_s == set_t and len(set_s)==len(set_t):
            for i in set_s:
                if s.count(i)==t.count(i):
                    return True
                else:
                    return False
        return False
        #T(n)=O(2n) 
        #S(n)=O(26)~O(1)           
       