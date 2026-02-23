from collections import defaultdict
from typing import List, Set, Any, Dict
from counting_sequences import CountingSequences
from basic_search_engine import BasicSearchEngine
import re 

class ContextOfPeople:
    def __init__(self, sentences_file : List[List[str]] , names_file : List[List[List[str]]], N : int = 0) -> None:
        """This function gets the preprocessed sentences and names and the N for the Kseqs.
        it also initializes dict of sentences, indexed."""
        self._sentences_file = sentences_file
        self._names_file = names_file
        self._N = N
        self._index_sentences()

    def _index_sentences(self) -> None:
        """This function indexes the sentences by running index."""
        self._sentences_index = defaultdict(list)
        for i, sentence in enumerate(self._sentences_file): 
            self._sentences_index[i] = sentence

    def _convert_list_to_string(self, list_of_words : List[str]) -> str:
        """This util function is just easy way to convert list of words to a string."""
        return ' '.join(list_of_words)
    
    def _is_person_in_sentence(self, name : List[List[Any]], sentence: List[str]) -> bool:
        """This function checks if the person appear in the sentence."""
        string_sentence = self._convert_list_to_string(sentence)
        if len(name) == 0: # if the name is empty,
            return False
        for main_name in name[0]: # iterate over all main names.
            pattern = fr'\b{re.escape(main_name)}\b'  # make sure to find the whole name
            if re.search(pattern, string_sentence):
                return True
        for other_name in name[1]: # iterate over all other names.
            if len(other_name) != 0: # if the other name is empty, skip it.
                string_other_name = self._convert_list_to_string(other_name)
                pattern = fr'\b{re.escape(string_other_name)}\b'  # make sure to find the whole name
                if re.search(pattern, string_sentence):
                    return True
        return False
    
    def context_in_text(self) -> None:
        """This function goes over all sentences, for each sentence it goes over all names and checks if the name is in the sentence,
        using the _is_person_in_sentence_function. If the name is in the sentence, it adds the sentence index to the person context,
        and returns dict with persons as keys and list of sentence indexes as values."""
        self._people_context = defaultdict(list)
        for sentence_index, sentence in enumerate(self._sentences_file):
            for name in self._names_file:
                if self._is_person_in_sentence(name, sentence):
                    string_name = self._convert_list_to_string(name[0])
                    self._people_context[string_name].append(sentence_index)
        # sorting the dictionary by keys.
        self._people_context_sorted = {key: self._people_context[key] for key in sorted(self._people_context)}

    def prepare_Kseq_dict(self) -> None:
        """This function prepares the Kseqs for each person in the sentences.
        For each person it gets the right sentence according to the sentence index,
        goes over all lengths of sequences required, and adds the Kseqs to the person context kseqs dict."""
        self.context_in_text() # prepare dict with persons and sentence indexes.
        self._people_context_kseq = defaultdict(set)
        sentences = self._sentences_index
        cs = CountingSequences(self._sentences_file) # uses the counting sequences class to find all n-sequences in sentence.
        for key in self._people_context_sorted: # iterate over all people.
            for sentence_index in self._people_context_sorted[key]: # iterate over all sentence indexes.
                for n in range(1,self._N+1): # iterate over all lengths of sequences.
                    k_sequence_dict = cs.add_sequences_in_sentence(sentences[sentence_index], n, {}) # get all n-sequences in the sentence.
                    for k_sequence in k_sequence_dict: 
                        self._people_context_kseq[key].add(k_sequence)
        
        self.convert_kseq_dict_to_string() # arrange the kseq dict to list of lists.

    
    def convert_kseq_dict_to_string(self) -> None:
        """This function converts the kseq dict to ordered list of lists."""
        self.kseq_list= []
        for key in self._people_context_kseq: 
            temp_list : List[str | List[List[str]]] = [key]
            keys_kseqs = [value.split() for value in self._people_context_kseq[key]] # split the kseqs to list of words.
            temp_list.append(BasicSearchEngine.sort_nested_list_alphabetically(keys_kseqs)) # sort the kseqs alphabetically.
            self.kseq_list.append(temp_list) 
    
    def get_k_sequence(self) -> List[List[str | List[List[str]]]]:
        return self.kseq_list
    
    def get_people_context(self) -> Dict[str, List[int]]:
        return self._people_context_sorted