import argparse
import json
import time
from typing import List, Optional
from task1 import Task1
from task2 import Task2
from task3 import Task3
from task4 import Task4
from task5 import Task5
from task6 import Task6
from task7 import Task7
from task8 import Task8
from task9 import Task9
from argparse import Namespace, ArgumentParser

def readargs(args: Optional[List[str]] = None) -> Namespace:
    parser: ArgumentParser = argparse.ArgumentParser(
        prog='Text Analyzer project',
    )
    # General arguments
    parser.add_argument('-t', '--task',
                        help="task number",
                        required=True
                        )
    parser.add_argument('-s', '--sentences',
                        help="Sentence file path",
                        )
    parser.add_argument('-n', '--names',
                        help="Names file path",
                        )
    parser.add_argument('-r', '--removewords',
                        help="Words to remove file path",
                        )
    parser.add_argument('-p', '--preprocessed',
                        action='append',
                        help="json with preprocessed data",
                        )
    # Task specific arguments
    parser.add_argument('--maxk',
                        type=int,
                        help="Max k",
                        )
    parser.add_argument('--fixed_length',
                        type=int,
                        help="fixed length to find",
                        )
    parser.add_argument('--windowsize',
                        type=int,
                        help="Window size",
                        )
    parser.add_argument('--pairs',
                        help="json file with list of pairs",
                        )
    parser.add_argument('--threshold',
                        type=int,
                        help="graph connection threshold",
                        )
    parser.add_argument('--maximal_distance',
                        type=int,
                        help="maximal distance between nodes in graph",
                        )
    parser.add_argument('--qsek_query_path',
                        help="json file with query path",
                        )
    return parser.parse_args(args)

def main() -> None:
    """This function gets the arguments and calls the relative function."""
    try:
        args: Namespace = readargs()
        requested_task = args.task
        if requested_task == '1':
            task1(args)
        elif requested_task == '2':
            task2(args)
        elif requested_task == '3':
            task3(args)
        elif requested_task == '4':
            task4(args)
        elif requested_task == '5':
            task5(args)
        elif requested_task == '6':
            task6(args)
        elif requested_task == '7':
            task7(args)
        elif requested_task == '8':
            task8(args)
        elif requested_task == '9':
            task9(args)
    except:
        print("Invalid input")

def task1(args: Namespace) -> None:
    """This function calls the Task1 class and preprocesses the sentences."""
    task = Task1(args.sentences, args.removewords, args.names)
    task.default_preprocess()
    task.print_preprocess()

def task2(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task2 class."""
    if args.maxk < 1:
        raise ValueError("Max k error")
    if args.preprocessed:
        task = Task2(None, None, args.maxk, args.preprocessed[0])
    else:
        task = Task2(args.sentences, args.removewords, args.maxk)
    task.deafult_count()
    task.print_count()

def task3(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task3 class."""
    if args.preprocessed:
        task = Task3(None, None, None, args.preprocessed[0])
    else:
        task = Task3(args.sentences, args.removewords, args.names)
    task.count_persons_mention()
    task.print_persons_mention()

def task4(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task4 class."""
    if args.preprocessed:
        task = Task4(None, None, args.qsek_query_path, args.preprocessed[0])
    else:
        task = Task4(args.sentences, args.removewords, args.qsek_query_path)
    task.search()
    task.print_search_results()

def task5(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task5 class."""
    if args.maxk < 1:
        raise ValueError("Max k error")
    if args.preprocessed:
        task = Task5(None, None, None, args.maxk, args.preprocessed[0])
    else:
        task = Task5(args.sentences, args.removewords, args.names, args.maxk)
    task.context()
    task.print_context()

def task6(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task6 class."""
    if args.preprocessed:
        task = Task6(None, None, None, args.windowsize, args.threshold, args.preprocessed[0])
    else:
        task = Task6(args.sentences, args.removewords, args.names, args.windowsize, args.threshold)
    task.find_direct_connections()
    task.print_direct_connections()

def task7(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task7 class."""
    if args.preprocessed:
        task = Task7(None, None, None, None, None, args.pairs, args.maximal_distance, args.preprocessed[0])
    else:
        task = Task7(args.sentences, args.removewords, args.names, args.windowsize, args.threshold, args.pairs, args.maximal_distance)
    task.find_indirect_connections()
    task.print_indirect_connections()

def task8(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task8 class."""
    if args.preprocessed:
        task = Task8(None, None, None, None, None, args.pairs, args.fixed_length, args.preprocessed[0])
    else:
        task = Task8(args.sentences, args.removewords, args.names, args.windowsize, args.threshold, args.pairs, args.fixed_length)
    task.find_indirect_connections_fixed()
    task.print_indirect_connections_fixed()

def task9(args: Namespace) -> None:
    """This function checks if the preprocessed data is given and calls the Task9 class."""
    if args.preprocessed:
        task = Task9(None, None, args.threshold, args.preprocessed[0])
    else:
        task = Task9(args.sentences, args.removewords, args.threshold)
    task.group_sentences_threshold()
    task.print_grouped_sentences()

if __name__=="__main__":
    main()
    