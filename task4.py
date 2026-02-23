import json
from typing import Optional, List, Tuple
from task1 import Task1

from basic_search_engine import BasicSearchEngine
class Task4:
    def __init__(self, sentences_path : Optional[str], remove_words_path : Optional[str], kseq_path : str, preprocess_path : Optional[str] = None):
        """This function gets the paths to the sentences, remove words, kseq and preprocess the sentences.
        if already preprocessed, it can be loaded from the preprocess_path."""
        with open(kseq_path) as kseq_file:
            data_kseq = json.load(kseq_file)
            self._kseq_keys = data_kseq['keys']
        if preprocess_path is not None:
            with open(preprocess_path) as json_file:
                data = json.load(json_file)
                self._preprocess_sentences = data['Question 1']['Processed Sentences']
        else:
            self._preprocess_sentences = self._to_process(sentences_path, remove_words_path)

    def _to_process(self, sentences_path : Optional[str], remove_words_path : Optional[str]) -> List[List[str] | str]:
        """This function preprocess only the sentences using the Task1 class."""
        task = Task1(str(sentences_path), str(remove_words_path))
        return task.sentence_preprocess()
    
    def search(self) -> None:
        """This function searches the kseqs in the sentences, using the BasicSearchEngine class."""
        self._search_engine = BasicSearchEngine(self._preprocess_sentences, self._kseq_keys)
        self._search_engine.search(self._kseq_keys)

    def print_search_results(self, path_to_save : Optional[str]= None) -> None:
        """This function prints the search results in a json format."""
        output = {
            f"Question 4" : {
            "K-Seq Matches": self._search_engine.get_search_result()
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)