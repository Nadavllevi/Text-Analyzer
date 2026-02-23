import pandas as pandas
import json
from typing import List, Optional, Tuple


from preprocessing import Preprocessing

class Task1:
    def __init__(self, sentences_path: str, remove_words_path: str, names_path: Optional[str] = None):
        """This init function initializes the Task1 class with the sentences_path, remove_words_path, and names_path if it is provided."""
        self._sentences_path = sentences_path
        if names_path is not None:
            self._names_path : Optional[str] = names_path
        else:
            self._names_path = None
        self._remove_words_path = remove_words_path
    
    def _read_files(self) -> None:
        """This function reads the csv files. if names_path is not provided, it will not read the names file."""
        self._sentences_file = pandas.read_csv(self._sentences_path)
        if self._names_path is not None:
            self._names_file = pandas.read_csv(self._names_path)
        self._remove_words_file = pandas.read_csv(self._remove_words_path)
    
    def _format_files(self) -> None:
        """This function formats the data in the files to lists."""
        self._formatted_sentences = self._sentences_file['sentence'].to_list()
        if self._names_path is not None: # only if names file is provided.
            self._formatted_names = self._names_file['Name'].to_list()
            self._formatted_other_names = self._names_file['Other Names'].to_list()
        self._formatted_remove_words = self._remove_words_file['words'].to_list()

    def sentence_preprocess(self) -> List[List[str] | str]:
        """This function calls the preprocessing class to preprocess just the sentences file if needed."""
        self._read_files()
        self._format_files()
        preprocessed = Preprocessing(self._formatted_sentences, None, None, self._formatted_remove_words)
        preprocessed.handle_sentences_file()
        return preprocessed.get_sentences()
    
    def default_preprocess(self) -> Tuple[List[List[str] | str], List[List[List[str] | List[List[str]]]]]:
        """This function calls the preprocessing class to preprocess the sentences and names files"""
        self._read_files()
        self._format_files()
        preprocessed = Preprocessing(self._formatted_sentences, self._formatted_names, self._formatted_other_names, self._formatted_remove_words)
        preprocessed.preprocess()
        self._sentences = preprocessed.get_sentences()
        self._names = preprocessed.get_names()
        return self._sentences, self._names
    
    def print_preprocess(self, path_to_save: Optional[str] = None) -> None:
        """If only preprocessing of sentences and names is needed, this function will print the preprocessed data."""
        output = {
            f"Question 1" : {
            "Processed Sentences": self._sentences,
            "Processed Names": self._names,
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)