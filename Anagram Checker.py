
# A function to check if two strings are anagrams of each other.
def anagram_checker():

    # Removes spaces between words
    word_one = word_1.replace(" ", "") 
    word_two = word_2.replace(" ", "")

    # lengths of words
    word_one_len = len(word_one)
    word_two_len = len(word_two)

    # Checks to see if the two words are anagrams of each other using the sorting technique.
    if word_one_len == word_two_len:

        word_one_list = list(word_one)
        word_two_list = list(word_two)

        word_one_list.sort()
        word_two_list.sort()

        compare_list = word_one_list == word_two_list
    else:
        return "The two strings are not anagrams of each other."

    if compare_list:
        return "The two strings are anagrams of each other."
    

word_1 = input("Enter the first word: ").strip().lower()
word_2 = input("Enter the second word: ").strip().lower()
output = anagram_checker()

print(output)