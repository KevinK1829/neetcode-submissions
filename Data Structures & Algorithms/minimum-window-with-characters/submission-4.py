class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if t == "":
            return ""

        tCount, window = {}, {}

        #get count of each letter in t
        for i in t:
            tCount[i] = 1 + tCount.get(i, 0)
        
        #Initialize have and need
        have, need = 0, len(tCount)
        #initialize resultings string and length
        res, resLen = [-1, -1], float("infinity")

        #start sldiing window
        l = 0
        #loop through input and get window count as you go through
        for r in range(len(s)):
            window[s[r]] = 1 + window.get(s[r], 0)

            #check if window has what tCount needs
            if s[r] in tCount and window[s[r]] == tCount[s[r]]:
                #has it so increment have
                have += 1
            
            #while window contains tCount update result
            while have == need:
                #update result
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                #pop from left
                window[s[l]] -= 1
                #check if popping took away something needed
                if s[l] in tCount and window[s[l]] < tCount[s[l]]:
                    have -= 1
                #increment left index 
                l += 1
        l, r = res
        return s[l:r + 1] if resLen != float("infinity") else ""
                





        