def matrix_chain_order(p):
    n = len(p)

    dp = [[0 for i in range(n)] for j in range(n)]

    for length in range(2, n):
        for i in range(1, n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = (dp[i][k] + dp[k + 1][j]
                        + p[i - 1] * p[k] * p[j])

                dp[i][j] = min(dp[i][j], cost)

    return dp[1][n - 1]


# Main program
p = [10, 20, 30, 40, 30]

result = matrix_chain_order(p)

print("Minimum number of multiplications:", result)