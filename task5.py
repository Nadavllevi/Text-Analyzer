import json
from typing import List, Optional, Tuple
from task1 import Task1

from context_of_people import ContextOfPeople
class Task5:
    def __init__(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str], kseq : int, preprocess_path : Optional[str] = None) -> None:
        """This function gets the paths to the sentences, remove words, names, kseq and preprocess the sentences and names.
        if already preprocessed, it can be loaded from the preprocess_path."""
        self._kseq = kseq
        if preprocess_path is not None:
            with open(preprocess_path) as json_file:
                data = json.load(json_file)
                self._preprocess_sentences = data['Question 1']['Processed Sentences']
                self._preprocess_names = data['Question 1']['Processed Names']
        else:
            self._preprocess_sentences, self._preprocess_names = self._to_process(sentences_path, remove_words_path, names_path)

    def _to_process(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str]) -> Tuple[List[List[str] | str], List[List[List[str] | List[List[str]]]]]:
        """This function preprocess the sentences and names using the Task1 class."""
        task = Task1(str(sentences_path), str(remove_words_path), str(names_path))
        return task.default_preprocess()
    
    def context(self) -> None:
        """This function gets the Kseqs from 1 to N in each sentence that certain people mentioned in it."""
        self._context = ContextOfPeople(self._preprocess_sentences, self._preprocess_names, self._kseq)
        self._context.prepare_Kseq_dict()

    def print_context(self, path_to_save : Optional[str]= None) -> None:
        """This function prints the k-sequences list of people in a json format."""
        output = {
            f"Question 5" : {
            "Person Contexts and K-Seqs": self._context.get_k_sequence()
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)