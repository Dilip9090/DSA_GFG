class Solution:
    def powerSet(self, s):
       #code here
        result = []
        self.find(0, "", s, result)
        return sorted(result)

    def find(self, idx, curr, s, result):
        if idx == len(s):
            result.append(curr)
            return
        
        curr += s[idx]
        self.find(idx + 1, curr, s, result)
        curr = curr[:-1]
        self.find(idx + 1, curr, s, result)