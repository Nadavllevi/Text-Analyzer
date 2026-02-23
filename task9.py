import json
from typing import Optional, List, Tuple
from task1 import Task1

from group_sentences import GroupSentences
class Task9:
    def __init__(self, sentences_path : Optional[str] , remove_words_path : Optional[str], threshold : int, preprocess_path : Optional[str] = None):
        """This function gets the threshold for common words between sentences,
        and preprocesses the sentences, if already preprocessed it can save them as attribute."""
        self._threshold = threshold
        if preprocess_path is not None:
            with open(preprocess_path) as json_file:
                data = json.load(json_file)
                self._preprocess_sentences = data['Question 1']['Processed Sentences']
        else:
            self._preprocess_sentences = self._to_process(sentences_path, remove_words_path)

    def _to_process(self, sentences_path : Optional[str], remove_words_path : Optional[str]) -> List[List[str] | str]:
        """This function preprocesses only the sentences using task 1."""
        task = Task1(str(sentences_path), str(remove_words_path))
        return task.sentence_preprocess()
    
    def group_sentences_threshold(self) -> None:
        """This function groups the sentences based on the threshold of common words between them."""
        gs = GroupSentences(self._preprocess_sentences, self._threshold)
        gs.group_sentences()
        gs.print_final_output()
        self.gs= gs
    
    def print_grouped_sentences(self, path_to_save : Optional[str] = None) -> None:
        """This function prints the grouped sentences in a json format."""
        output = {
            f"Question 9" : {
            "group Matches": self.gs.get_final_output()
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)
    