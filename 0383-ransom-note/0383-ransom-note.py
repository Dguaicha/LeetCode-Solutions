class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        dict1 = {}
        dict2 = {}

        for char in ransomNote:
            if char not in dict1:
                dict1[char] = 1
            else:
                dict1[char] += 1

        for char in magazine:
            if char not in dict2:
                dict2[char] = 1
            else:
                dict2[char] +=1

        for key in dict1:
            if (key in dict2):
                if (dict1[key] > dict2[key]):
                    return False
            else:
                return False
        
        return True