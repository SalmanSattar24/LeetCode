# # 3825 - Apply Substitutions
#
# Difficulty: Medium
#
# You are given a replacements mapping and a text string that may contain
# placeholders formatted as %var%, where each var corresponds to a key in the
# replacements mapping. Each replacement value may itself contain one or more such
# placeholders. Each placeholder is replaced by the value associated with its
# corresponding replacement key.
#
# Return the fully substituted text string which does not contain any
# placeholders.
#
#
# Example 1:
#
#
# Input: replacements = [["A","abc"],["B","def"]], text = "%A%_%B%"
#
# Output: "abc_def"
#
# Explanation:
#
#
# The mapping associates "A" with "abc" and "B" with "def". Replace %A% with "abc"
# and %B% with "def" in the text. The final text becomes "abc_def".
#
#
#
# Example 2:
#
#
# Input: replacements = [["A","bce"],["B","ace"],["C","abc%B%"]], text =
# "%A%_%B%_%C%"
#
# Output: "bce_ace_abcace"
#
# Explanation:
#
#
# The mapping associates "A" with "bce", "B" with "ace", and "C" with "abc%B%".
# Replace %A% with "bce" and %B% with "ace" in the text. Then, for %C%, substitute
# %B% in "abc%B%" with "ace" to obtain "abcace". The final text becomes
# "bce_ace_abcace".
#
#
#
#
# Constraints:
#
#
# 1 <= replacements.length <= 10 Each element of replacements is a two-element
# list [key, value], where:
#
# key is a single uppercase English letter. value is a non-empty string of at most
# 8 characters that may contain zero or more placeholders formatted as %<key>%.
#
#
# All replacement keys are unique. The text string is formed by concatenating all
# key placeholders (formatted as %<key>%) randomly from the replacements mapping,
# separated by underscores. text.length == 4 * replacements.length - 1 Every
# placeholder in the text or in any replacement value corresponds to a key in the
# replacements mapping. There are no cyclic dependencies between replacement keys.
#

class Solution:
    def applySubstitutions(self, replacements: List[List[str]], text: str) -> str:
        """
        Apply substitutions to text recursively until no more substitutions are possible
        Args:
            replacements: List of [key, value] pairs for substitution
            text: Input text containing placeholders
        Returns:
            Fully substituted text with no placeholders
        Time: O(n * m) where n is text length, m is number of substitutions
        Space: O(n) for storing transformed text
        """
        # Convert replacements to dictionary for O(1) lookup
        replace_map = {key : val for key, val in replacements}
        
        def process_text(current_text):
            # Track if any substitutions were made in this pass
            changes_made = False
            result = current_text
            
            # Check for each possible substitution
            for key, val in replace_map.items():
                # Create placeholder pattern %key%
                pattern = f"%{key}%"
                
                # If pattern exists in text
                if pattern in result:
                    # Replace pattern with value
                    result = result.replace(pattern, val)
                    changes_made = True
            
            # If we made changes, process again for nested substitutions
            if changes_made == True:
                return process_text(result)
            
            # No more substitutions possible
            return result
        
        return process_text(text)
        


'''
### Example walkthrough:
Input: 
replacements = [["A","abc"],["B","def"]], text = "%A%_%B%"

Step 1: First pass
- Find %A% -> replace with "abc"
- Text becomes: "abc_%B%"

Step 2: Second pass
- Find %B% -> replace with "def"
- Text becomes: "abc_def"

Step 3: Third pass
- No more patterns found
- Return "abc_def"

### Key points:
1. Uses recursive approach to handle nested substitutions
2. Converts replacements to dictionary for efficient lookup
3. Processes text until no more changes are possible
4. Handles edge cases like:
   - No substitutions needed
   - Multiple occurrences of same placeholder
   - Nested substitutions


'''