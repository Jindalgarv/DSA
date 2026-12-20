class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs={'(':')','{':'}','[':']'}
        pair={']':'[','}':'{',')':'('}
        for ch in s:
            if ch not in pair:
                stack.append(ch)
            else:
                if stack and stack.pop()==pair[ch]:
                    continue
                else:
                    return False
        return not stack