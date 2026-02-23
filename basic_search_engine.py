from collections import defaultdict
from typing import List, Set, Any
import re

class BasicSearchEngine:
    def __init__(self, sentences : List[List[str]], keys : List[List[str]]) -> None:
        self._sentences = sentences
        self._keys : List[List[str]] | Set[Any] = keys

    @staticmethod
    def sort_nested_list_alphabetically(list_to_sort : List[List[str]]) -> List[List[str]]:
        """This function sorts a list of lists represnting sentences alphabetically."""
        return sorted(list_to_sort, key=lambda sentence: " ".join(sentence))

    def _convert_list_to_string(self, list_of_words: List[str]) -> str:
        """This util function is just easy way to convert list of words to a string"""        
        return ' '.join(list_of_words)
    
    def remove_duplicates(self, list_of_lists : List[List[str]] | Set[Any]) -> Set[Any]:
        """This function removes duplicates from a list of lists, by converting them to nested sentences to tuples and then to sets."""
        return set(tuple(inner_list) for inner_list in list_of_lists)

    def prepare_dict(self) -> None:
        """This function prepares a dictionary of keys and sentences,
        where the key is a word and the value is a list of sentences containing the key."""
        self._Kseq_dict = defaultdict(list)
        self._keys = self.remove_duplicates(self._keys) # ensure no duplicates.
        for sentence in self._sentences:
            sentence_in_string= self._convert_list_to_string(sentence)
            for key in self._keys: # iterate over all keys.
                if len(key) != 0: # if the key is empty, skip it.
                    key_in_string = self._convert_list_to_string(key)
                    pattern = fr'\b{key_in_string}\b'  # make sure to find the whole name.
                    if re.search(pattern, sentence_in_string): # if the exact key is found in the sentence, than add the sentence to the dictionary.
                        self._Kseq_dict[key_in_string].append(sentence) 
        for key in self._Kseq_dict:
            self._Kseq_dict[key] = self.sort_nested_list_alphabetically(self._Kseq_dict[key]) # sort the sentences alphabetically for each key.

    def _search_key(self, key: str) -> List[List[str]]:
        """This function returns the right value for given key. if the key not in the dict,
        means it doesn't appear in the sentences, it will return empty list."""
        # from here finding key sentences is O(1) operation.
        if key not in self._Kseq_dict:
            return []
        return self._Kseq_dict[key]

    def search(self, keys_to_search: List[List[str]]) -> None:
        """This function searches for each key from the keys_to_search list in the sentences and returns the dict with found keys,
        matched to sentences containing the key."""
        self.prepare_dict()
        self._search_result = {}
        keys_to_search = self.sort_nested_list_alphabetically(keys_to_search) # sort because set does not guarantee order, and required sorted list in the output.
        for key in keys_to_search:
            temp_key = self._convert_list_to_string(key)
            sentences_found = self._search_key(temp_key)
            if len(sentences_found) > 0:
                self._search_result[temp_key] = sentences_found

    def get_search_result(self) -> List[List[Any]] | List[str]: 
        """This function returns the search result as a list of lists."""
        return [[key, value] for key, value in self._search_result.items()]