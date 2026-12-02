class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_s = ''.join(char for char in s if char.isalnum())
        i = 0
        j = len(cleaned_s) - 1

        while i < j: 
            if cleaned_s[i].lower() != cleaned_s[j].lower():
                return False
            i += 1
            j -= 1

        return True
