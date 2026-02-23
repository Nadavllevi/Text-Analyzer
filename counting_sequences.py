from typing import List, Dict, Any

class CountingSequences:
    def __init__(self, sentences_file : List[List[str]], k_value : int = 0) -> None:
        """This function initializes the CountingSequences class. if one of the functions in this class is needed not by task 2,
        the k_value can be set to 0, and must not be in used."""
        self.sentences_file = sentences_file
        self.k_value = k_value
    
    def add_sequences_in_sentence(self, sentence: List[str], n : int, previous_sequence_dict: Dict[str , int]) -> Dict[str , int]:
        """This function adds sequences of length n in a sentence to a dictionary. 
        The dictionary contains the sequences as keys and their counts as values."""
        
        sequence_counts = previous_sequence_dict # not using defultdict to be able using this function in various scenarios.
        # sliding window to count sequences.
        for i in range(len(sentence) - n + 1): # create a window of n words.
            sequence = self._convert_list_to_string(sentence[i:i + n])  # create a str so it will be hashable.
            if sequence not in sequence_counts:
                sequence_counts[sequence] = 1
            else:
                sequence_counts[sequence] += 1
        return sequence_counts
    
    def _convert_list_to_string(self, list_of_words: List[str]) -> str:
        """This util function is just easy way to convert list of words to a string."""
        return ' '.join(list_of_words)
    
    def sort_dict_keys_lexicographically(self, sequence_dict: Dict[str, int]) -> List[List[object]]:
        """This function sorts the keys of a dictionary lexicographically and returns a list of lists."""
        sorted_items = sorted(sequence_dict.items())
        nested_list = [[key, value] for key, value  in sorted_items]
        return nested_list
    
    def compute_sequence_counts(self) -> None:
        """This function computes the counts of sequences of each n length from 1 to K in the sentences."""
        # count sequences in each sentence.
        self._k_sequence_counts = []
        for n in range(1, self.k_value + 1): # iterate over all n from 1 to k.
            sorted_sequence_counts : List[Any] = [] 
            sorted_sequence_counts.append(f"{n}_seq")
            sequence_counts : Dict[str, int] = {} # dictionary to store the sequences and their counts.
            for sentence in self.sentences_file:  # iterate over all sentences.
                sequence_counts = self.add_sequences_in_sentence(sentence, n, sequence_counts) # calls the function to add n-sequences in a sentence
            sorted_sequence_counts.append(self.sort_dict_keys_lexicographically(sequence_counts)) # sort the sequences lexicographically.
            self._k_sequence_counts.append(sorted_sequence_counts)
    
    def get_k_sequence_counts(self) -> List[List[List[str] | str]]:
        return self._k_sequence_counts