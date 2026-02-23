import json
from task1 import Task1
from typing import List, Optional

from counting_sequences import CountingSequences
class Task2:
    def __init__(self, sentences_path : Optional[str], remove_words_path : Optional[str], kseq : int, preprocess_path : Optional[str] = None) -> None:
        """This function initializes the Task2 object, if the preprocess_path is not None, it will load the preprocessed sentences from the file,
         otherwise it will call preprocessing function for the sentences and store them in the attribute."""
        self._kseq = kseq
        if preprocess_path is not None:
            with open(preprocess_path) as json_file:
                data = json.load(json_file)
                self._preprocess_sentences = data['Question 1']['Processed Sentences']        
        else:
            self._preprocess_sentences = self._to_process(sentences_path, remove_words_path)

    def _to_process(self, sentences_path : Optional[str], remove_words_path : Optional[str]) -> List[List[str] | str]:
        """This function preprocesses the sentences by calling the Task1 class and its sentence_preprocess function."""
        task = Task1(str(sentences_path), str(remove_words_path))
        return task.sentence_preprocess() # preprocess only the sentences.
    
    def deafult_count(self) -> None:
        """This function computes the k-sequences list with their counts and stores it in the attribute."""
        self._counted_sequences = CountingSequences(self._preprocess_sentences, self._kseq)
        self._counted_sequences.compute_sequence_counts()
        
    def print_count(self, path_to_save : Optional[str]= None) -> None:
        """This function prints the k-sequences list with their counts in a json file, or in the console if the path_to_save is None."""
        output = {
            f"Question 2" : {
            f"{self._kseq}-Seq Counts": self._counted_sequences.get_k_sequence_counts()
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)

    

