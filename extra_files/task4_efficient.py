class BasicSearchEngine:
    def _sort_nested_list_alphabetically(self, list_to_sort):
        return sorted(list_to_sort, key=lambda sentence: " ".join(sentence))
    
    def __init__(self, sentences, keys):
        self._sentences = sentences
        self._keys = self._sort_nested_list_alphabetically(keys)

    def _index_sentences(self):
        """This function maps all the words in the text by giving them coordinates."""
        self._word_index_dict = {}
        self._sentences_indexed = {}
        for line_index, sentence in enumerate(self._sentences):
            self._sentences_indexed[line_index] = sentence

            for place_index, word in enumerate(sentence):
                if word in self._word_index_dict:
                    self._word_index_dict[word].append((line_index, place_index))
                else:
                    self._word_index_dict[word] = [(line_index, place_index)]
    
    def _search_sequence(self, sequence: list[str]):
        # sequence is sentence we are searching in text.
        word_index_dict = self._word_index_dict
        lines_found = []
        is_matching = True
        if len(sequence) == 0:
            return lines_found
        if sequence[0] in word_index_dict:
            first_word = sequence[0]  
            for coordinates in word_index_dict[first_word]:
                is_matching = True
                sequence_index = 1
                while is_matching and sequence_index < len(sequence):
                    word = sequence[sequence_index]
                    searching_index = 0
                    if word not in word_index_dict:
                        is_matching = False
                        break
                    while word_index_dict[word][searching_index][0] < coordinates[0]:
                        searching_index += 1
                    if word_index_dict[word][searching_index][0] != coordinates[0]:
                        is_matching = False
                    if word_index_dict[word][searching_index][1] != coordinates[1] + 1:
                        is_matching = False
                    sequence_index += 1
            if is_matching:
                lines_found.append(coordinates[0])
        return lines_found
    
    def _convert_list_to_string(self, list_of_words):
        return ' '.join(list_of_words)
    
    def search(self):
        self._index_sentences()
        print(self._word_index_dict)
        self._search_result = []
        
        for key in self._keys:
            key = self._sort_nested_list_alphabetically(key)
            temp_list = [self._convert_list_to_string(key)]
            print(key)
            key_appear_in = self._search_sequence(key)
            for line_index in key_appear_in:
                temp_list.append([self._sentences_indexed[line_index]])
            if len(temp_list) > 1:
                self._search_result.append(temp_list)
    
    def get_search_result(self):
        return self._search_result

                    






        

