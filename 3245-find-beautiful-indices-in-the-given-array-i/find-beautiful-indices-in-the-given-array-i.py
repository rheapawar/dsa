class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        #planning
        """
        looking for where string s contains a as a substr and when s contains b as a substring and the difference between j and i is less than or equal to k

        basically want to have it where u are using the substr func on the string and if u find one that is in that index then u want to look for b, and then if u find a matching
        """
        start_i = 0
        start_j = 0
        res = []
        i = s.find(a)
        j = s.find(b)
        while i!= -1 and j!=-1:
            if abs(j - i) <= k:
                res.append(i)
                i = s.find(a, i+1)
            elif j < i:
                j = s.find(b, j+1)
            else:
                i = s.find(a, i+1)
        return res
            
        