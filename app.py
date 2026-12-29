def longest_common_subsequence(text1: str, text2: str) -> str:
    """
    Finds and returns the Longest Common Subsequence (LCS) 
    between two given strings using dynamic programming.
    """
    m = len(text1)
    n = len(text2)
    
    # Create a 2D DP array to store lengths of longest common subsequence
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Build the dp array from bottom up
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                
    # Backtrack to find the actual LCS string
    i, j = m, n
    lcs_chars = []
    
    while i > 0 and j > 0:
        if text1[i - 1] == text2[j - 1]:
            lcs_chars.append(text1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
            
    # The characters were collected in reverse order
    return "".join(reversed(lcs_chars))


if __name__ == "__main__":
    string1 = "AGGTAB"
    string2 = "GXTXAYB"
    
    result = longest_common_subsequence(string1, string2)
    print(f"String 1: {string1}")
    print(f"String 2: {string2}")
    print(f"Longest Common Subsequence: {result}")
