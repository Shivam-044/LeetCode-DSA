class Solution(object):
    def lengthOfLongestSubstring(self, s):
        char_map = {}
        left = 0
        max_length = 0
        
        for right in range(len(s)):
            char = s[right]
            
            # If the character is already in the map and within the current window
            if char in char_map and char_map[char] >= left:
                # Move the left pointer past the last seen index of this character
                left = char_map[char] + 1
            
            # Store/update the character's most recent index
            char_map[char] = right
            
            # Update the maximum length found
            current_window_size = right - left + 1
            if current_window_size > max_length:
                max_length = current_window_size
                
        return max_length