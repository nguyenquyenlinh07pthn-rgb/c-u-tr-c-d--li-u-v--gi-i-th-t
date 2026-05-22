def permutations(nums):
    result = []
    def backtrack(path, remaining):
        if len(path) == len(nums):
            result.append(path.copy())
            return
        for i in range(len(remaining)):
            path.append(remaining[i])
            backtrack(path, remaining[:i] + remaining[i+1:])
            path.pop()
    backtrack([], nums)
    return result
print(permutations([1, 2, 3]))