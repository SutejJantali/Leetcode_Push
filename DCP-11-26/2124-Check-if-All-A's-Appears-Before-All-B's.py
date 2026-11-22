class Solution:
    def checkString(self, s: str) -> bool:
        flag = True

        for c in s:
            if c == 'b':
                flag = False
            
            if flag == False and c == 'a':
                return False
        
        return True