import json
from typing import Optional, List
from task6 import Task6

from indirect_connection_people import IndirectConnectionPeople
class Task7:
    def __init__(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str], window_size : Optional[int], threshold : Optional[int], pairs_path : str, distance : int, direct_connection_path : Optional[str] = None ,exact_distance : bool =False) -> None:
        """This function gets the path of the sentences, the path of the remove words, the path of the names, the window size and the threshold and finds direct connection using task 6,
          if the data is already specifying direct connections, the path of the preprocessed data. it also recives pairs to find the indirect connections, the maximum distance for two indirect pairs."""
        self._distance = distance
        self._exact_distance = exact_distance
        with open(pairs_path) as json_file:
            data = json.load(json_file)
            self._pairs_path = data['keys']
        if direct_connection_path is not None:
            with open(direct_connection_path) as json_file:
                data = json.load(json_file)
                self._pair_matches = data['Question 6']['Pair Matches']
        else:
            self._pair_matches = self._to_process(sentences_path, remove_words_path, names_path, window_size, threshold)

    def _to_process(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str], window_size : Optional[int], threshold : Optional[int]) -> List[List[List[str]]]:
        """This function uses task 6 to find the direct connections."""
        task = Task6(str(sentences_path), str(remove_words_path), str(names_path), window_size, threshold) # type: ignore
        return task.find_direct_connections()
    
    def find_indirect_connections(self) -> List[List[object]]:
        """This function finds the indirect connections."""
        ic = IndirectConnectionPeople(self._pair_matches)
        self._connections = ic.indirect_connections(self._pairs_path, self._distance, self._exact_distance)
        return self._connections
        
    def print_indirect_connections(self, path_to_save : Optional[str] = None) -> None:
        """This function prints the indirect connections in a json format."""
        output = {
            f"Question 7" : {
            'Pair Matches': self._connections
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)