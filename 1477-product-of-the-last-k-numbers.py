# # 1477 - Product of the Last K Numbers
#
# Difficulty: Medium
#
# Design an algorithm that accepts a stream of integers and retrieves the product
# of the last k integers of the stream.
#
# Implement the ProductOfNumbers class:
#
#
# ProductOfNumbers() Initializes the object with an empty stream. void add(int
# num) Appends the integer num to the stream. int getProduct(int k) Returns the
# product of the last k numbers in the current list. You can assume that always
# the current list has at least k numbers.
#
#
# The test cases are generated so that, at any time, the product of any contiguous
# sequence of numbers will fit into a single 32-bit integer without overflowing.
#
#
# Example:
#
#
# Input ["ProductOfNumbers","add","add","add","add","add","getProduct","getProduct
# ","getProduct","add","getProduct"] [[],[3],[0],[2],[5],[4],[2],[3],[4],[8],[2]]
#
# Output [null,null,null,null,null,null,20,40,0,null,32]
#
# Explanation ProductOfNumbers productOfNumbers = new ProductOfNumbers();
# productOfNumbers.add(3);        // [3] productOfNumbers.add(0);        // [3,0]
# productOfNumbers.add(2);        // [3,0,2] productOfNumbers.add(5);        //
# [3,0,2,5] productOfNumbers.add(4);        // [3,0,2,5,4]
# productOfNumbers.getProduct(2); // return 20. The product of the last 2 numbers
# is 5 * 4 = 20 productOfNumbers.getProduct(3); // return 40. The product of the
# last 3 numbers is 2 * 5 * 4 = 40 productOfNumbers.getProduct(4); // return 0.
# The product of the last 4 numbers is 0 * 2 * 5 * 4 = 0 productOfNumbers.add(8);
# // [3,0,2,5,4,8] productOfNumbers.getProduct(2); // return 32. The product of
# the last 2 numbers is 4 * 8 = 32
#
#
#
# Constraints:
#
#
# 0 <= num <= 100 1 <= k <= 4 * 104 At most 4 * 104 calls will be made to add and
# getProduct. The product of the stream at any point in time will fit in a 32-bit
# integer.
#
#
#
# Follow-up: Can you implement both GetProduct and Add to work in O(1) time
# complexity instead of O(k) time complexity?

class ProductOfNumbers:
    def __init__(self):
        """
        Initializes the object with an empty stream.
        We maintain a prefix product list where prefix_product[i] stores the product of all numbers up to index i.
        The first element is set to 1 to handle edge cases when computing products.
        """
        self.prefix_product = [1]  # Prefix product list initialized with 1
        self.size = 0  # Tracks the number of elements added

    def add(self, num: int) -> None:
        """
        Appends the integer num to the stream.
        If num is 0, we reset the prefix product list since any product involving 0 will be 0.
        Otherwise, we multiply the last prefix product by num and append it.
        """
        if num == 0:
            # Reset prefix product list since any product involving 0 is 0
            self.prefix_product = [1]
            self.size = 0
        else:
            # Compute new prefix product by multiplying the last stored product with num
            new_val = self.prefix_product[-1] * num
            self.prefix_product.append(new_val)
            self.size += 1  # Increment size counter

    def getProduct(self, k: int) -> int:
        """
        Returns the product of the last k numbers in the current list.
        If k is greater than the number of stored elements, return 0 (since a zero was encountered).
        Otherwise, compute the product using the prefix product list.
        """
        if k > self.size:
            return 0  # If k exceeds available elements, return 0

        # Compute product using prefix division trick:
        # Product of last k elements = (Total product) / (Product before last k elements)
        entire_prefix_product = self.prefix_product[-1]  # Product of all elements so far
        prefix_product_before_k = self.prefix_product[self.size - k]  # Product before last k elements

        return entire_prefix_product // prefix_product_before_k  # Integer division to get the result

        


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)
