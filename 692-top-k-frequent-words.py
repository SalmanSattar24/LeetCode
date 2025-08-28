# # 692 - Top K Frequent Words
#
# Difficulty: Medium
#
# Given an array of strings words and an integer k, return the k most frequent
# strings.
#
# Return the answer sorted by the frequency from highest to lowest. Sort the words
# with the same frequency by their lexicographical order.
#
#
# Example 1:
#
#
# Input: words = ["i","love","leetcode","i","love","coding"], k = 2 Output:
# ["i","love"] Explanation: "i" and "love" are the two most frequent words. Note
# that "i" comes before "love" due to a lower alphabetical order.
#
#
# Example 2:
#
#
# Input: words = ["the","day","is","sunny","the","the","the","sunny","is","is"], k
# = 4 Output: ["the","is","sunny","day"] Explanation: "the", "is", "sunny" and
# "day" are the four most frequent words, with the number of occurrence being 4,
# 3, 2 and 1 respectively.
#
#
#
# Constraints:
#
#
# 1 <= words.length <= 500 1 <= words[i].length <= 10 words[i] consists of
# lowercase English letters. k is in the range [1, The number of unique words[i]]
#
#
#
# Follow-up: Could you solve it in O(n log(k)) time and O(n) extra space?

class HeapItem:
    def __init__(self, word: str, count: int) -> None:
        self.word = word
        self.count = count
    
    def __lt__(self, compare_to) -> bool:
        # Define the comparison logic for the heap
        # If counts are the same, compare words lexicographically (reverse order for min-heap)
        if self.count == compare_to.count:
            return self.word > compare_to.word
        # Otherwise, compare counts (min-heap based on count)
        return self.count < compare_to.count

class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        
        # Count the frequency of each word
        counter = Counter(words)
        
        # Use a min-heap to keep track of the top k most frequent words
        heap = []
        for word, freq in counter.items():
            # Create a new HeapItem for each word and its frequency
            item = HeapItem(word, freq)
            # Push the HeapItem onto the heap
            heapq.heappush(heap, item)
            # If heap size exceeds k, pop the smallest (freq, word) pair
            if len(heap) > k:
                heapq.heappop(heap)
        
        # Extract words from heap into a list
        res = []
        while heap:
            w = heapq.heappop(heap)
            res.append(w.word)
        
        # Reverse the result list to get the correct order
        return res[::-1]