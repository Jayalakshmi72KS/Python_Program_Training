class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        
        # Initialize prefix with the first string
        prefix = strs[0]
        
        for i in range(1, len(strs)):
            # Shorten the prefix until it matches the start of the current string
            while not strs[i].startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""                     
        
        return prefix
