from typing import List
from context_of_people import ContextOfPeople

class DirectConnectionPeople:
    def __init__(self, sentences_file : List[List[str]], names_file : List[List[List[str]]], window_size : int, threshold : int) -> None:
        """This function gets the processed sentences and names file and the window size K and threshold to find the direct connections between people.
        It also initialize instance of ContextOfPeople class to get dict of people and the sentences they appear in."""
        self._sentences_file = sentences_file
        self._names_file = names_file
        self._window_size = window_size
        self._threshold = threshold

        cop= ContextOfPeople(sentences_file, names_file)
        cop.context_in_text()
        self._people_context = cop.get_people_context()
    
    def _sentences_in_window(self, person1 : str, person2 : str, window : List[int]) -> bool:
        """This function checks if two people have sentences in a window."""
        in_window = False
        for sentence_1_index in self._people_context[person1]:
            if sentence_1_index in window:
                in_window = True
        for sentence_2_index in self._people_context[person2]:
            if sentence_2_index in window:
                return True and in_window
        return False
    
    def find_direct_connections(self) -> List[List[List[str]]]:
        """This function goes connect edges between people based on the threshold and window size K."""
        main_names = list(self._people_context.keys())
        edges = {}
        
        # mapping all possible Nodes (peoples) pairs.
        for i, person1 in enumerate(main_names):
            for person2 in main_names[i + 1:]:
                edges[(person1, person2)] = 0

        # sliding window to count the connections.
        for start in range(len(self._sentences_file) - self._window_size + 1):
            window = [sentence_index for sentence_index in range(start, start + self._window_size)] # window is list of sentence indexes.
            for (person1, person2) in edges.keys(): # iterate over all possible pairs.
                if self._sentences_in_window(person1, person2, window): # check if the two people have sentences in the window.
                    edges[(person1, person2)] += 1 
        # filtering the connections based on the threshold.
        connections = [[person1.split(), person2.split()] for (person1, person2), count in edges.items()
            if count >= self._threshold
        ]
        return sorted(connections)
