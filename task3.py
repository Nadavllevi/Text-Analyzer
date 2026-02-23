import json
from typing import Optional, List, Tuple
from task1 import Task1

from counting_person_mention import CountingPersonMention
class Task3:
    def __init__(self, sentences_path : Optional[str], remove_words_path : Optional[str], names_path : Optional[str], preprocess_path : Optional[str] = None):
        """This function gets the sentences, remove words and names path and preprocess the sentences and names,
        if already preprocessed, it can be loaded from the preprocess_path."""
        if preprocess_path is not None:
            with open(preprocess_path) as json_file:
                data = json.load(json_file)
                self._preprocess_sentences = data['Question 1']['Processed Sentences']
                self._preprocess_names = data['Question 1']['Processed Names']
        else:
            self._preprocess_sentences, self._preprocess_names = self._to_process(sentences_path, remove_words_path, names_path)

    def _to_process(self, sentences_path: Optional[str], remove_words_path : Optional[str], names_path : Optional[str]) -> Tuple[List[List[str] | str], List[List[List[str] | List[List[str]]]]]:
        """This function preprocess the sentences and names using the Task1 class."""
        task = Task1(str(sentences_path), str(remove_words_path), str(names_path))
        return task.default_preprocess()
    
    def count_persons_mention(self) -> None:
        """This function counts all persons mention in the sentences."""
        self._counted_persons = CountingPersonMention(self._preprocess_sentences, self._preprocess_names)
        self._counted_persons.count_persons_mention()

    def print_persons_mention(self, path_to_save : Optional[str] = None) -> None:
        """This function prints the persons mention in the sentences in a json format."""
        output = {
            f"Question 3" : {
            "Name Mentions": self._counted_persons.get_persons_mention()
            }
        }
        if path_to_save is None: # if path to save is not provided, print to console.
            print(json.dumps(output, indent=4))
        else:
            with open(path_to_save, 'w') as outfile:
                json.dump(output, outfile, indent=4)