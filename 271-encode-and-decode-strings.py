# # 271 - Encode and Decode Strings
#
# Difficulty: Medium
#
# Design an algorithm to encode a list of strings to a string. The encoded string
# is then sent over the network and is decoded back to the original list of
# strings.
#
# Machine 1 (sender) has the function:
#
#
# string encode(vector<string> strs) { // ... your code return encoded_string; }
# Machine 2 (receiver) has the function:
#
#
# vector<string> decode(string s) { //... your code return strs; }
#
#
# So Machine 1 does:
#
#
# string encoded_string = encode(strs);
#
#
# and Machine 2 does:
#
#
# vector<string> strs2 = decode(encoded_string);
#
#
# strs2 in Machine 2 should be the same as strs in Machine 1.
#
# Implement the encode and decode methods.
#
# You are not allowed to solve the problem using any serialize methods (such as
# eval).
#
#
# Example 1:
#
#
# Input: dummy_input = ["Hello","World"] Output: ["Hello","World"] Explanation:
# Machine 1: Codec encoder = new Codec(); String msg = encoder.encode(strs);
# Machine 1 ---msg---> Machine 2
#
# Machine 2: Codec decoder = new Codec(); String[] strs = decoder.decode(msg);
#
#
# Example 2:
#
#
# Input: dummy_input = [""] Output: [""]
#
#
#
# Constraints:
#
#
# 1 <= strs.length <= 200 0 <= strs[i].length <= 200 strs[i] contains any possible
# characters out of 256 valid ASCII characters.
#
#
#
# Follow up: Could you write a generalized algorithm to work on any possible set
# of characters?

class Codec:

    def encode(self, strs: List[str]) -> str:
        """
        Encodes a list of strings to a single string.
        The encoding strategy is to prefix each string with its length followed by a special delimiter (e.g., '#').
        This allows us to separate and reconstruct original strings on decoding.
        """
        res = []
        for string in strs:
            # Add the length of the string followed by a delimiter
            res.append(str(len(string)))
            res.append('#')
            # Add the actual string
            res.append(string)
        # Join all parts into one single string and return
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        """
        Decodes a single encoded string back into a list of strings.
        Follows the format of '<length>#<string>' repeatedly, using that to extract each string.
        """
        res = []
        i = 0
        while i < len(s):
            # Find the position of the delimiter to isolate the length field
            j = i
            while s[j] != '#':
                j += 1
            # Extract the length of the string
            word_len = int(s[i:j])
            # Move past the delimiter
            i = j + 1
            # Extract the string using the obtained length
            res.append(s[i:i + word_len])
            # Move to the start of the next encoded string
            i = i + word_len
        return res
