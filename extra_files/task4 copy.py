from counting_sequences import CountingSequences
import json
import pprint
class BasicSearchEngine:
    def _sort_nested_list_alphabetically(self, list_to_sort):
        return sorted(list_to_sort, key=lambda sentence: " ".join(sentence))
    
    def __init__(self, sentences, keys):
        self._sentences = sentences
        self._keys = self._sort_nested_list_alphabetically(keys)

    def _prepare_Kseq_dict(self, n: int):
        cs = CountingSequences(self._sentences)
        Kseq_dict = {}
        for sentence in self._sentences:
            temp_sentence_count = cs.add_sequences_in_sentence(sentence, n, {})
            for key in temp_sentence_count:
                if key in Kseq_dict:
                    Kseq_dict[key].append(sentence)
                else:
                    Kseq_dict[key] = [sentence]
        for key in Kseq_dict:
            Kseq_dict[key] = self._sort_nested_list_alphabetically(Kseq_dict[key])
        return Kseq_dict
    
    def _get_relevant_Kseq_dicts(self):
        relevant_Kseq_dicts = {}
        for key in self._keys:
            if len(key) not in relevant_Kseq_dicts:
                relevant_Kseq_dicts[len(key)] = self._prepare_Kseq_dict(len(key))
        return relevant_Kseq_dicts
    
    def _convert_list_to_string(self, list_of_words):
        return ' '.join(list_of_words)
    
    def search(self):
        relevant_Kseq_dicts = self._get_relevant_Kseq_dicts()
        self._search_result = {}
        for key in self._keys:
            # from here finding key sentences is O(1) operation
            temp_key= self._convert_list_to_string(key)
            if temp_key in relevant_Kseq_dicts[len(key)]:
                if len(relevant_Kseq_dicts[len(key)][temp_key]) > 0:
                    self._search_result[temp_key] = relevant_Kseq_dicts[len(key)][temp_key]
                    
        


    def get_search_result(self):
         return [[key, value] for key, value in self._search_result.items()]



        

