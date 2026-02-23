from typing import List, Dict, Any
from counting_sequences import CountingSequences

class CountingPersonMention:
    def __init__(self, sentences_file : List[List[str]], names_file : List[List[List[str]]]) -> None:
        """This function gets the preprocessed sentences and names files as lists."""
        self._sentences_file = sentences_file
        self._names_file = names_file
    
    def _create_names_dict(self) -> None:
        """This function creates a dictionary with the names as keys and the other names as values.
        it also initialize a dictionary with the names as keys and the count of mentions as values."""
        self._names_dict_count = {}
        self._names_dict = {}
        for name in self._names_file:
            joined_lst_other_name = []
            joined_main_name = ' '.join(name[0])

            for other_name in name[1]:
                joined_other_name = ' '.join(other_name)
                joined_lst_other_name.append(joined_other_name)

            self._names_dict_count[joined_main_name] = 0
            self._names_dict[joined_main_name] = joined_lst_other_name

    def _is_nickname_in_name(self, name: str, nicknames: List[str]) -> bool:
        """This function prevents counting the name if it includes one of its nicknames."""
        for nickname in nicknames:
            if nickname == name:
                return True 
        return False
    
    def _count_string_mentions(self, search_string: str) -> object | int:
        """This function counts the mentions of a string, recived as list of words, in the sentences file."""
        words_count = len(search_string.split())
        cs = CountingSequences(self._sentences_file) # create object of CountingSequences.
        same_length_sequence : Dict[str, int] = {} # initalize empty dictionary, for add sequences method from CountingSequences.
        for sentence in self._sentences_file: # iterate over the sentences.
            same_length_sequence = cs.add_sequences_in_sentence(sentence, words_count, same_length_sequence) # gets all sequences in right length of the search string.
        ordered_sequence = cs.sort_dict_keys_lexicographically(same_length_sequence) # sort the sequences lexicographically.
        # make binary search to find the search string in the ordered sequence.
        left, right = 0, len(ordered_sequence) - 1
        if words_count == 3:
            print(ordered_sequence)

        while left <= right:
            mid = (left + right) // 2
            current_string = str(ordered_sequence[mid][0])
            # if search string is found.
            if current_string == search_string:
                return ordered_sequence[mid][1]

            # if search string is smaller, search in the left half.
            elif search_string < current_string:
                right = mid - 1

            # if search string is larger, search in the right half.
            else:
                left = mid + 1

        # search string is not found.
        return 0
    
    def _count_name_mentions(self) -> None:
        """This function goes over the names and othernames, each main name is counted, and the other names counted too."""
        for name in self._names_dict:
            if len(self._names_dict[name]) != 0: # check if there are other names.
                for other_name in self._names_dict[name]: # iterate over other names.
                    self._names_dict_count[name] += self._count_string_mentions(other_name) # type: ignore
            splitted_name = name.split()
            for part_name in splitted_name: # iterate over main name parts, to count each one of them
                if not self._is_nickname_in_name(part_name, self._names_dict[name]): # check if the part name is not a nickname
                    self._names_dict_count[name] += self._count_string_mentions(part_name) # type: ignore
    
    def count_persons_mention(self) -> None:
        """This function counts the number of times each person is mentioned."""
        self._create_names_dict()
        self._count_name_mentions()
        cs = CountingSequences(self._sentences_file)
        self._count_name_list : List[List[object]] = cs.sort_dict_keys_lexicographically(self._names_dict_count) # again using the CountingSequences class to sort the dictionary.
        self._remove_empty_values()

    def _remove_empty_values(self) -> None:
        """This function saves a final list with only the names that were mentioned."""
        temp_lst = []
        for lst in self._count_name_list:
            if lst[1] != 0:
                temp_lst.append(lst)
        self._count_name_list = temp_lst

    def get_persons_mention(self) -> List[List[object]]:
        return self._count_name_list
        
        
    


    
        