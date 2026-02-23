import json
from typing import Optional, List, Tuple
from task1 import Task1

from direct_connection_people import DirectConnectionPeople
class Task6:
    def __init__(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str], window_size : int, threshold : int, preprocess_path : Optional[str] = None) -> None:
        """This function gets the sentences, remove words and names path and preprocesses the data,
        if already preprocessed then it can be loaded from the preprocess_path. 
        It also gets the window size and threshold for the direct connection people task."""
        self.window_size = window_size
        self.threshold = threshold
        if preprocess_path is not None:
            with open(preprocess_path) as json_file:
                data = json.load(json_file)
                self._preprocess_sentences = data['Question 1']['Processed Sentences']
                self._preprocess_names = data['Question 1']['Processed Names']
        else:
            self._preprocess_sentences, self._preprocess_names = self._to_process(sentences_path, remove_words_path, names_path)

    def _to_process(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str]) -> Tuple[List[List[str] | str], List[List[List[str] | List[List[str]]]]]:
        """This function preprocesses the data if not already preprocessed."""
        task = Task1(str(sentences_path), str(remove_words_path), str(names_path))
        return task.default_preprocess()
    
    def find_direct_connections(self) -> List[List[List[str]]]:
        """This function finds the direct connections between the people. for given window size and threshold."""
        dc = DirectConnectionPeople(self._preprocess_sentences, self._preprocess_names, self.window_size, self.threshold)
        self.connections = dc.find_direct_connections()
        return self.connections

    def print_direct_connections(self, path_to_save : Optional[str]= None) -> None:
        """This function prints the direct connections between the people in a json format."""
        output = {
            f"Question 6" : {
            "Pair Matches": self.connections
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)