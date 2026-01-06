
class Solution:

    def lengthOfLongestSubstring(self, s: str) -> int:
        # Approach here is to to a caterpillar crawl across the string:
        # https://codility.com/media/train/13-CaterpillarMethod.pdf
        # We'll crawl up the string and add the next letter to our
        # substring. We'll keep note of the start position of the
        # substring. This substring will be tracked as a list so that
        # in cases where the next letter occurs already, we can simply
        # find out the position of the initial occurrence in the whole
        # string by adding it's substring index to the substring start
        # position. There's some gaps to fill in but that's the gist

        # You can assign more than one variable to the
        # same value
        current_position = substring_start_position = 0
        substring = ''
        length_of_longest = 0
        while current_position < len(s):
            current_letter = s[current_position]
            if current_letter not in substring:
                # Add letter to substring
                substring += current_letter
                # Increase position on string by 1
                current_position += 1
            else:
                # Update longest longness
                length_of_longest = max(length_of_longest, len(substring))
                # Find out where we've seen this before in our substring
                index_of_letter = substring.index(current_letter)
                # Update substring start position
                substring_start_position += index_of_letter
                # Bin everything from before we saw this letter last
                substring = substring[index_of_letter + 1:]
        length_of_longest = max(length_of_longest, len(substring))
        return length_of_longest
