class Longest_prefix:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        # Start by assuming the first string is the longest common prefix
        prefix = strs[0]

        # Compare the prefix with each string in the list
        for s in strs[1:]:
            # While the current string doesn't start with the prefix, shorten the prefix
            while not s.startswith(prefix):
                prefix = prefix[:-1]  # Remove the last character
                if prefix == "":
                    return ""  # No common prefix

        return prefix
