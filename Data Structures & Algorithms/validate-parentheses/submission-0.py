class Solution:
    def isValid(self, s: str) -> bool:
        dict = {')':'(', '}':'{', ']':'['} # keys are closings
        lst = []
        for i in s:
            if i in dict.values(): # if opener
                lst.append(i)
            if i in dict.keys(): # if closer 
                if not lst: # lst is empty
                    return False
                elif lst[-1] != dict[i]: # last element is not opener
                    return False
                lst.pop() 

        if not lst: # stack is empty
            return True
        return False
