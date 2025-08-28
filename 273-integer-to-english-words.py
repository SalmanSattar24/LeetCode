# # 273 - Integer to English Words
#
# Difficulty: Hard
#
# Convert a non-negative integer num to its English words representation.
#
#
# Example 1:
#
#
# Input: num = 123 Output: "One Hundred Twenty Three"
#
#
# Example 2:
#
#
# Input: num = 12345 Output: "Twelve Thousand Three Hundred Forty Five"
#
#
# Example 3:
#
#
# Input: num = 1234567 Output: "One Million Two Hundred Thirty Four Thousand Five
# Hundred Sixty Seven"
#
#
#
# Constraints:
#
#
# 0 <= num <= 231 - 1
#

class Solution:
    """
    Converts integers to their English word representation.
    LeetCode 273: Integer to English Words
    
    Example:
    Input: 1234567
    Output: "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
    """
    
    def numberToWords(self, num: int) -> str:
        """
        Convert number to English words.
        
        Args:
            num: Non-negative integer to convert
            
        Returns:
            String containing English word representation
        """
        # Special case: zero has unique representation
        if num == 0:
            return "Zero"
            
        # Dictionary for single digit numbers (1-9)
        ones = {
            1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five',
            6: 'Six', 7: 'Seven', 8: 'Eight', 9: 'Nine'
        }
        
        # Dictionary for special teen numbers (10-19)
        teens = {
            10: 'Ten', 11: 'Eleven', 12: 'Twelve', 13: 'Thirteen', 
            14: 'Fourteen', 15: 'Fifteen', 16: 'Sixteen', 
            17: 'Seventeen', 18: 'Eighteen', 19: 'Nineteen'
        }
        
        # Dictionary for multiples of ten (20-90)
        tens = {
            2: 'Twenty', 3: 'Thirty', 4: 'Forty', 5: 'Fifty',
            6: 'Sixty', 7: 'Seventy', 8: 'Eighty', 9: 'Ninety'
        }

        def decompose(num):
            """
            Recursively decomposes number into list of English words.
            
            Strategy: Break number into chunks and process each chunk:
            - 1-9: Use ones dictionary
            - 10-19: Use teens dictionary
            - 20-99: Use tens dictionary + recursive call for ones
            - 100-999: Process hundreds place + recursive call
            - 1000+: Process each group of 3 digits with appropriate suffix
            
            Args:
                num: Number to decompose
                
            Returns:
                List of strings representing English words
            """
            # Base case: no number to process
            if num == 0:
                return []

            # Case 1: Single digit (1-9)
            if num < 10:
                return [ones[num]]
            
            # Case 2: Teen numbers (10-19)
            if num < 20:
                return [teens[num]]
            
            # Case 3: Two digit numbers (20-99)
            # Split into tens and ones place
            if num < 100:
                return [tens[num // 10]] + decompose(num % 10) 
            
            # Case 4: Three digit numbers (100-999)
            # Format: [x hundred] + rest
            if num < 1000:
                return [ones[num // 100], 'Hundred'] + decompose(num % 100)
            
            # Case 5: Larger numbers
            # Process in groups of three digits with appropriate suffix
            for val, word in [
                (1000000000, 'Billion'),  # Process billions
                (1000000, 'Million'),      # Process millions
                (1000, 'Thousand')         # Process thousands
            ]:
                if num >= val:
                    # Split into: current group + suffix + remaining digits
                    return decompose(num // val) + [word] + decompose(num % val)

            return []
        
        # Convert word list to space-separated string
        return ' '.join(decompose(num))