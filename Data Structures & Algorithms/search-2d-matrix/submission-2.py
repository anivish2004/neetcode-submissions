class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        m = len(matrix)
        n = len(matrix[0])

        for i in range(m):

            l = 0
            r = n - 1

            while l <= r:

                mid = (l + r) // 2

                if matrix[i][mid] == target:
                    return True

                elif matrix[i][mid] < target:
                    l = mid + 1

                else:
                    r = mid - 1

        return False