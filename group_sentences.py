from collections import defaultdict
from typing import List, Set, Sequence,Tuple
from itertools import combinations

class GroupSentences:
    def __init__(self, sentences_file : List[List[str]], threshold : int):
        """This function gets the preprocessed sentences and the threshold for common words between sentences."""
        self._sentences_file = sentences_file
        self._threshold = threshold
    
    def _index_sentences(self) -> None:
        """This function indexes the sentences by running index."""
        self._sentences_index = defaultdict(list)
        for i, sentence in enumerate(self._sentences_file):
            self._sentences_index[i] = sentence

    def _match_word_to_sentence(self) -> None:
        """This function matches each word to all the sentences it appears in, using a dict."""
        self._word_to_sentence = defaultdict(set) # save indexs of sentences in set for quicker access.
        for sentence_index, sentence in enumerate(self._sentences_file):
            for word in sentence:
                self._word_to_sentence[word].add(sentence_index) 

    def _build_sentence_graph(self) -> None:
        """This function builds a graph of sentences, structured as dict of sets, where each sentence index is a node and the set contains all connected nodes (sentences)."""
        self._sentence_graph = defaultdict(set)
        sentence_pair_counts : defaultdict[Tuple[int, int],int] = defaultdict(int) # count the number of common words between two sentences.

        for word, sent_indices in self._word_to_sentence.items(): # goes over all words and their sentence indices, meaning two sentences have the word in common.
            # sort the sentence indices in list to get unique pairs.
            for i, j in combinations(sorted(sent_indices), 2):  # get all unique pairs of sentences directly from the set.
                sentence_pair_counts[(i, j)] += 1 # count the number of common words between these two sentences.
        
        # add edges to the graph based on the threshold
        for (i, j), count in sentence_pair_counts.items():
            if count >= self._threshold:
                self._sentence_graph[i].add(j)
                self._sentence_graph[j].add(i) # undirected graph, so add both directions.

    def dfs(self, node : int, graph : defaultdict[int, set[int]], visited : Set[int], group: List[int]) -> None:
        """Depth-First Search to explore all reachable sentences- 
        This function starts from unvisited sentence and explore all its connected nodes (sentences), and adding them to the group."""
        visited.add(node) # mark the node as visited
        group.append(node)
        for neighbor in graph[node]: # explore all neighbors
            if neighbor not in visited: # breaking condition, stop if the node is already visited.
                self.dfs(neighbor, graph, visited, group)

    def find_groups(self) -> None:
        """This function goes through all nodes that havent been visited and explore all connected nodes"""
        visited : Set[int] = set() # initialize visited set, because once we attach a node to a group, we don't want to attach it to another group- inteconnected groups.
        self._groups : List[List[int]] = []
        for node in self._sentence_graph:
            if node not in visited: # meaning we didn't attach this node to any group yet.
                group : List[int] = []
                self.dfs(node, self._sentence_graph, visited, group)
                self._groups.append(group) # add the group to the list of groups.
        
    def group_sentences(self) -> None:
        """This function sorts the resulted groups, and adds all isolated nodes as their own groups."""
        self._index_sentences()
        self._match_word_to_sentence()
        self._build_sentence_graph()
        self.find_groups()
        group_sentences = []

        
        for group in self._groups: 
            sentences = [self._sentences_index[idx] for idx in group] # get sentences in group by their index.
            sentences.sort()  # sort sentences within the group
            group_sentences.append(sentences) # add the group to the list of groups.

        # identify isolated nodes (sentences that never appeared in the graph)
        all_nodes = set(range(len(self._sentences_file)))  
        grouped_nodes = set(node for group in self._groups for node in group)  # nodes that were grouped
        isolated_nodes = all_nodes - grouped_nodes  # Nodes with no connections

        # add isolated nodes as their own groups
        for node in isolated_nodes:
            group_sentences.append([self._sentences_index[node]])
        
        # sort calls lambda function for each group, to determine how it should be sorted
        # lambda and returns tuple of length of group and first sentence in group, so sort by length and then by first sentence alphabetically.
        group_sentences.sort(key=lambda g: (len(g), ' '.join(g[0]) if g and g[0] else ""))  # use first sentence for alphabetical order.

        self._group_sentences = group_sentences
    
    def print_final_output(self) -> None:
        """This function arrange the final output in a list of lists, where each list contains the group number and the group sentences."""
        self._final_output = []
        
        for i, group in enumerate(self._group_sentences, 1):
            self._final_output.append([f"Group {i}", group])
    
    def get_final_output(self) -> List[List[Sequence[Sequence[str]]]]:
        return self._final_output