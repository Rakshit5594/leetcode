def lengthOfLongestSubstring(self, s: str) -> int:
    substring = set()
    start = 0
    max_len = 0

    for i in range(len(s)):
        while s[i] in substring:
            substring.remove(s[start])
            start += 1

        substring.add(s[i])
        max_len = max(max_len, i - start + 1)

    return max_len


print(lengthOfLongestSubstring(0, "abcabcbb"))  # 3
