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
        start, minLen = 0, float("infinity")

        #start sldiing window
        l = 0
        #loop through input and get window count as you go through
        for r, c in enumerate(s):
            window[c] = 1 + window.get(c, 0)

            #check letter and
            if c in tCount and window[c] == tCount[c]:
                #has it so increment have
                have += 1


            #while window contains tCount update result
            while have == need:
                #update result
                if (r - l + 1) < minLen:
                    start, minLen = l, r - l + 1
                    
                #pop from left
                window[s[l]] -= 1
                #check if popping took away something needed
                if s[l] in tCount and window[s[l]] < tCount[s[l]]:
                    have -= 1
                #increment left index 
                l += 1

        return s[start:start + minLen] if minLen != float("infinity") else ""
                





        