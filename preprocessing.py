from typing import List, Union, Optional, Dict

WHITE_SPACE = ' '

class Preprocessing:
    def __init__(self, sentences_file: List[str], names_file: Optional[List[str]], other_names_file: Optional[List[str]], remove_words_file: List[str]) -> None:
        """This init function recives the files as lists, and initializes the class with the files. 
        if names_file is not provided, it will recive none in that parameter."""
        self._sentences_file = sentences_file # recived as list of strings, each string is sentence.
        self._names_file= names_file
        self._other_names_file = other_names_file
        self._remove_words_file = remove_words_file

    def _preproccess_file(self, to_remove_list: List[str]) -> List[str]:
        """This function removes punctuation, multiple spaces, white space at the begining and end of the sentence,
        lower case the sentence, and calls another function to remove unwanted words."""
        remove_words = set(self._remove_words_file)
        processed = []
        for sentence in to_remove_list:
            # remove punctuation.
            rm_punc_sentence = ''.join(WHITE_SPACE if not (char.isalpha() or char.isdigit()) else char for char in sentence)

            # remove multiple spaces.
            words = rm_punc_sentence.split()
            rm_mul_space = WHITE_SPACE.join(words)

            # remove white space at the begining the end of the sentence.
            rm_end_start = rm_mul_space.strip()
            
            # lower case.
            lowered = rm_end_start.lower()

            # remove unwanted words
            words = lowered.split()  # split the mid-processed string into words.
            cleaned = [word for word in words if word not in remove_words]  
            cleaned_str = ' '.join(cleaned)

            processed.append(cleaned_str)

        return processed
    
    def _split_list_into_words(self, to_split_list: List[str]) -> List[List[str]]:
        """This function splits the preprocessed sentences strings into list of words."""
        splitted = []
        for sentence in to_split_list:
            splitted.append(sentence.split())
        return splitted
    
    def _remove_empty(self, to_remove_list: List[List[str]] | List[str] | List[List[str] | str]) -> List[List[str] | str]:
        """This function removes empty sentences or names from the list."""
        removed = []
        for object in to_remove_list:
            if len(object) != 0:
                removed.append(object)
        return removed
    
    def handle_sentences_file(self) -> None:
        """This function preprocesses only the sentences file, if needed, only the sentences file can be preprocessed."""    
        self._sentences_file = self._preproccess_file(self._sentences_file)
        splitted_sentences  = self._split_list_into_words(self._sentences_file)
        self._handled_sentences : List[List[str] | str] = self._remove_empty(splitted_sentences)
        

    def _handle_names_file(self) -> None:
        """This function preprocesses the names file."""
        if self._names_file is not None:
            self._names_file = self._preproccess_file(self._names_file)
            self._handled_names : List[List[str] | str] = self._remove_empty(self._names_file)
        
    def _handle_other_names_file(self) -> None:
        """This function is removing nan values from names that don't have other names,
        preprocessing the other names values, and arranging the other names to be list of lists of words."""
        new_list = []
        if self._other_names_file is not None:
            for othernames in self._other_names_file:
                if (isinstance(othernames, str)):
                    othernames_lst = othernames.split(',')
                    othernames_lst = self._preproccess_file(othernames_lst)
                    othernames_removed = self._remove_empty(othernames_lst)
                    new_list.append(othernames_removed)  
                else:
                    new_list.append('')
            self._handled_other_names = new_list

    def _ignore_duplicates(self) -> None:
        """This function ignores duplicates in the names file, while creating a dictionary with 
        the names as keys and the other names as values."""
        # ignore duplicates.
        self._names_dict : Dict[str, List[str]] = {}
        for index, name in enumerate(self._handled_names): 
            if name not in self._names_dict:
                self._names_dict[name] = self._handled_other_names[index] # type: ignore

    def _arrange_names_list(self) -> None:
        """This function arranges the names list to be list of lists of words, as required in the output."""
        self._final_names = []
        for key, value in self._names_dict.items():
            if isinstance(value, list):
                self._final_names.append([key.split()] + [[values.split() for values in value]])
            else:
                self._final_names.append([key.split()]+[[]])
        
    def preprocess(self) -> None:
        """This function preprocesses the sentences file, names file, other names file."""
        self.handle_sentences_file()
        self._handle_names_file()
        self._handle_other_names_file()
        self._ignore_duplicates()
        self._arrange_names_list()
        
    def get_sentences(self) -> List[List[str] | str]:
        return self._handled_sentences
    
    def get_names(self) -> List[List[Union[List[str], List[List[str]]]]]:
        return self._final_names