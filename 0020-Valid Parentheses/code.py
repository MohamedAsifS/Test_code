class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        maps={")":"(","}":"{","]":"["}
        for i in s:
            if i in maps.values():
                stack.append(i)
            elif i in maps.keys():
                if not stack or maps[i]!=stack.pop():
                     return False
        return not stack
        