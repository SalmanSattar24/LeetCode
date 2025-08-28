# # 861 - Flipping an Image
#
# Difficulty: Easy
#
# Given an n x n binary matrix image, flip the image horizontally, then invert it,
# and return the resulting image.
#
# To flip an image horizontally means that each row of the image is reversed.
#
#
# For example, flipping [1,1,0] horizontally results in [0,1,1].
#
#
# To invert an image means that each 0 is replaced by 1, and each 1 is replaced by
# 0.
#
#
# For example, inverting [0,1,1] results in [1,0,0].
#
#
#
# Example 1:
#
#
# Input: image = [[1,1,0],[1,0,1],[0,0,0]] Output: [[1,0,0],[0,1,0],[1,1,1]]
# Explanation: First reverse each row: [[0,1,1],[1,0,1],[0,0,0]]. Then, invert the
# image: [[1,0,0],[0,1,0],[1,1,1]]
#
#
# Example 2:
#
#
# Input: image = [[1,1,0,0],[1,0,0,1],[0,1,1,1],[1,0,1,0]] Output:
# [[1,1,0,0],[0,1,1,0],[0,0,0,1],[1,0,1,0]] Explanation: First reverse each row:
# [[0,0,1,1],[1,0,0,1],[1,1,1,0],[0,1,0,1]]. Then invert the image:
# [[1,1,0,0],[0,1,1,0],[0,0,0,1],[1,0,1,0]]
#
#
#
# Constraints:
#
#
# n == image.length n == image[i].length 1 <= n <= 20 images[i][j] is either 0 or
# 1.
#

class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        
        ROWS, COLS = len(image), len(image[0])


        for row in range(ROWS):
            
            left, right = 0, COLS - 1

            while left <= right:
                
                # horizontal flip
                image[row][left], image[row][right] = image[row][right], image[row][left]

                # bit flip
                image[row][left] = image[row][left] ^ 1
                if left != right:
                    image[row][right] = image[row][right] ^ 1

                left += 1
                right -= 1
        
        return image