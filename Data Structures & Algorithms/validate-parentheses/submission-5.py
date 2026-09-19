class Solution:
    def isValid(self, s: str) -> bool:
        right = []

        for bracket in s:
            if bracket == "(" or bracket == "[" or bracket == "{":
                right.append(bracket)
            if bracket == ")" or bracket == "]" or bracket == "}":
                if len(right) == 0:
                    return False
                if right[-1] == "(" and bracket == "]" or right[-1] == "(" and bracket == "}":
                    return False
                if right[-1] == "[" and bracket == ")" or right[-1] == "[" and bracket == "}":
                    return False
                if right[-1] == "{" and bracket == ")" or right[-1] == "{" and bracket == "]":
                    return False
                right.pop()

        return len(right) == 0