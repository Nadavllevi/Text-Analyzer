import json
from typing import List, Optional
from task7 import Task7

class Task8:
    def __init__(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str], window_size : Optional[int], threshold : Optional[int], pairs_path : str, distance : int, direct_connection_path : Optional[str] = None) -> None:
        """This function initializes task 7 object, but gives it True flag to declare that it requires exact distance between words for indirect connections."""
        self._task = Task7(sentences_path, remove_words_path, names_path, window_size, threshold, pairs_path, distance, direct_connection_path, True)
    
    def find_indirect_connections_fixed(self) -> List[List[object]]:
        """This function finds indirect connections between pairs of words in exact distance, using task 7."""
        self._connections= self._task.find_indirect_connections()
        return self._connections
    
    def print_indirect_connections_fixed(self, path_to_save : Optional[str]= None) -> None:
        """This function prints indirect connections between pairs of words in exact distance, using task 7, in a json format."""
        output = {
            f"Question 8" : {
            'Pair Matches': self._connections
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)