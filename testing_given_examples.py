from task1 import Task1
from task2 import Task2
from task3 import Task3 
from task4 import Task4
from task5 import Task5
from task6 import Task6
from task7 import Task7
from task8 import Task8
from task9 import Task9
import json


def are_jsons_identical(file1, file2):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        json1 = json.load(f1)
        json2 = json.load(f2)
    return json1 == json2

def test_task1_example1():
    test_example1 = Task1('2_examples/Q1_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q1_examples/example_1/people_small_1.csv')
    test_example1.default_preprocess()
    test_example1.print_preprocess('Outputs/output_file_task1_example1.json')

    assert are_jsons_identical('Outputs/output_file_task1_example1.json', '2_examples/Q1_examples/example_1/Q1_result1.json') == True

def test_task1_example2():
    test_example2 = Task1('2_examples/Q1_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q1_examples/example_2/people_small_2.csv')
    test_example2.default_preprocess()
    test_example2.print_preprocess('Outputs/output_file_task1_example2.json')

    assert are_jsons_identical('Outputs/output_file_task1_example2.json', '2_examples/Q1_examples/example_2/Q1_result2.json') == True

def test_task1_example3():
    test_example3 = Task1('2_examples/Q1_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q1_examples/example_3/people_small_3.csv')
    test_example3.default_preprocess()
    test_example3.print_preprocess('Outputs/output_file_task1_example3.json')

    assert are_jsons_identical('Outputs/output_file_task1_example3.json', '2_examples/Q1_examples/example_3/Q1_result3.json') == True

def test_task2_example1():
    test_example1 = Task2('2_examples/Q2_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', 3)
    test_example1.deafult_count()
    test_example1.print_count('Outputs/output_file_task2_example1.json')

    assert are_jsons_identical('Outputs/output_file_task2_example1.json', '2_examples/Q2_examples/example_1/Q2_result1.json') == True

def test_task2_example2():
    test_example2 = Task2('2_examples/Q2_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', 4)
    test_example2.deafult_count()
    test_example2.print_count('Outputs/output_file_task2_example2.json')

    assert are_jsons_identical('Outputs/output_file_task2_example2.json', '2_examples/Q2_examples/example_2/Q2_result2.json') == True

def test_task2_example3():
    test_example3 = Task2('2_examples/Q2_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', 5)
    test_example3.deafult_count()
    test_example3.print_count('Outputs/output_file_task2_example3.json')

    assert are_jsons_identical('Outputs/output_file_task2_example3.json', '2_examples/Q2_examples/example_3/Q2_result3.json') == True

def test_task3_example1():
    test_example1 = Task3('2_examples/Q3_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q3_examples/example_1/people_small_1.csv')
    test_example1.count_persons_mention()
    test_example1.print_persons_mention('Outputs/output_file_task3_example1.json')

    assert are_jsons_identical('Outputs/output_file_task3_example1.json', '2_examples/Q3_examples/example_1/Q3_result1.json') == True

def test_task3_example2():
    test_example2 = Task3('2_examples/Q3_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q3_examples/example_2/people_small_2.csv')
    test_example2.count_persons_mention()
    test_example2.print_persons_mention('Outputs/output_file_task3_example2.json')

    assert are_jsons_identical('Outputs/output_file_task3_example2.json', '2_examples/Q3_examples/example_2/Q3_result2.json') == True

def test_task3_example3():
    test_example3 = Task3('2_examples/Q3_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q3_examples/example_3/people_small_3.csv')
    test_example3.count_persons_mention()
    test_example3.print_persons_mention('Outputs/output_file_task3_example3.json')

    assert are_jsons_identical('Outputs/output_file_task3_example3.json', '2_examples/Q3_examples/example_3/Q3_result3.json') == True

def test_task3_example4():
    test_example4 = Task3('2_examples/Q3_examples/example_4/sentences_small_4.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q3_examples/example_4/people_small_4.csv')
    test_example4.count_persons_mention()
    test_example4.print_persons_mention('Outputs/output_file_task3_example4.json')

    assert are_jsons_identical('Outputs/output_file_task3_example4.json', '2_examples/Q3_examples/example_4/Q3_result4.json') == True

def test_task4_example1():
    test_example1 = Task4('2_examples/Q4_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q4_examples/example_1/kseq_query_keys_1.json')
    test_example1.search()
    test_example1.print_search_results('Outputs/output_file_task4_example1.json')

    assert are_jsons_identical('Outputs/output_file_task4_example1.json', '2_examples/Q4_examples/example_1/Q4_result1.json') == True

def test_task4_example2():
    test_example2 = Task4('2_examples/Q4_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q4_examples/example_2/kseq_query_keys_2.json')
    test_example2.search()
    test_example2.print_search_results('Outputs/output_file_task4_example2.json')

    assert are_jsons_identical('Outputs/output_file_task4_example2.json', '2_examples/Q4_examples/example_2/Q4_result2.json') == True

def test_task4_example3():
    test_example3 = Task4('2_examples/Q4_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q4_examples/example_3/kseq_query_keys_3.json')
    test_example3.search()
    test_example3.print_search_results('Outputs/output_file_task4_example3.json')

    assert are_jsons_identical('Outputs/output_file_task4_example3.json', '2_examples/Q4_examples/example_3/Q4_result3.json') == True

def test_task4_example4():
    test_example4 = Task4('2_examples/Q4_examples/example_4/sentences_small_4.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q4_examples/example_4/kseq_query_keys_4.json')
    test_example4.search()
    test_example4.print_search_results('Outputs/output_file_task4_example4.json')

    assert are_jsons_identical('Outputs/output_file_task4_example4.json', '2_examples/Q4_examples/example_4/Q4_result4.json') == True

def test_task5_example1():
    test_example1 = Task5('2_examples/Q5_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q5_examples/example_1/people_small_1.csv', 3)
    test_example1.context()
    test_example1.print_context('Outputs/output_file_task5_example1.json')

    assert are_jsons_identical('Outputs/output_file_task5_example1.json', '2_examples/Q5_examples/example_1/Q5_result1.json') == True

def test_task5_example2():
    test_example2 = Task5('2_examples/Q5_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q5_examples/example_2/people_small_2.csv', 4)
    test_example2.context()
    test_example2.print_context('Outputs/output_file_task5_example2.json')

    assert are_jsons_identical('Outputs/output_file_task5_example2.json', '2_examples/Q5_examples/example_2/Q5_result2.json') == True

def test_task5_example3():
    test_example3 = Task5('2_examples/Q5_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q5_examples/example_3/people_small_3.csv', 5)
    test_example3.context()
    test_example3.print_context('Outputs/output_file_task5_example3.json')

    assert are_jsons_identical('Outputs/output_file_task5_example3.json', '2_examples/Q5_examples/example_3/Q5_result3.json') == True

def test_task5_example4():
    test_example4 = Task5('2_examples/Q5_examples/example_4/sentences_small_4.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q5_examples/example_4/people_small_4.csv', 6)
    test_example4.context()
    test_example4.print_context('Outputs/output_file_task5_example4.json')

    assert are_jsons_identical('Outputs/output_file_task5_example4.json', '2_examples/Q5_examples/example_4/Q5_result4.json') == True

def test_task6_example1():
    test_example1 = Task6('2_examples/Q6_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q6_examples/example_1/people_small_1.csv', 4, 4)
    test_example1.find_direct_connections()
    test_example1.print_direct_connections('Outputs/output_file_task6_example1.json')

    assert are_jsons_identical('Outputs/output_file_task6_example1.json', '2_examples/Q6_examples/example_1/Q6_result1_w4_t4.json') == True

def test_task6_example2():
    test_example1 = Task6('2_examples/Q6_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q6_examples/example_2/people_small_2.csv', 3, 2)
    test_example1.find_direct_connections()
    test_example1.print_direct_connections('Outputs/output_file_task6_example2.json')

    assert are_jsons_identical('Outputs/output_file_task6_example2.json', '2_examples/Q6_examples/example_2/Q6_result2_w3_t2.json') == True

def test_task6_example3():
    test_example1 = Task6('2_examples/Q6_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q6_examples/example_3/people_small_3.csv', 5, 2)
    test_example1.find_direct_connections()
    test_example1.print_direct_connections('Outputs/output_file_task6_example3.json')

    assert are_jsons_identical('Outputs/output_file_task6_example3.json', '2_examples/Q6_examples/example_3/Q6_result2_w5_t2.json') == True

def test_task6_example4():
    test_example1 = Task6('2_examples/Q6_examples/example_4/sentences_small_4.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q6_examples/example_4/people_small_4.csv', 5, 1)
    test_example1.find_direct_connections()
    test_example1.print_direct_connections('Outputs/output_file_task6_example4.json')

    assert are_jsons_identical('Outputs/output_file_task6_example4.json', '2_examples/Q6_examples/example_4/Q6_result2_w5_t1.json') == True

def test_task7_example1():
    test_example1= Task7('2_examples/Q7_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q7_examples/example_1/people_small_1.csv', 5, 2, '2_examples/Q7_examples/example_1/people_connections_1.json', 1000)
    test_example1.find_indirect_connections()
    test_example1.print_indirect_connections('Outputs/output_file_task7_example1.json')

    assert are_jsons_identical('Outputs/output_file_task7_example1.json', '2_examples/Q7_examples/example_1/Q7_result1_w5_t2.json') == True

def test_task7_example2():
    test_example2= Task7('2_examples/Q7_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q7_examples/example_2/people_small_2.csv', 3, 2, '2_examples/Q7_examples/example_2/people_connections_2.json', 1000)
    test_example2.find_indirect_connections()
    test_example2.print_indirect_connections('Outputs/output_file_task7_example2.json')

    assert are_jsons_identical('Outputs/output_file_task7_example2.json', '2_examples/Q7_examples/example_2/Q7_result2_w3_t2.json') == True

def test_task7_example3():
    test_example3= Task7('2_examples/Q7_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q7_examples/example_3/people_small_3.csv', 5, 2, '2_examples/Q7_examples/example_3/people_connections_3.json', 1000)
    test_example3.find_indirect_connections()
    test_example3.print_indirect_connections('Outputs/output_file_task7_example3.json')

    assert are_jsons_identical('Outputs/output_file_task7_example3.json', '2_examples/Q7_examples/example_3/Q7_result3_w5_t1.json') == True

def test_task7_example4():
    test_example4= Task7('2_examples/Q7_examples/example_4/sentences_small_4.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q7_examples/example_4/people_small_4.csv', 5, 2, '2_examples/Q7_examples/example_4/people_connections_4.json', 1000)
    test_example4.find_indirect_connections()
    test_example4.print_indirect_connections('Outputs/output_file_task7_example4.json')

    assert are_jsons_identical('Outputs/output_file_task7_example4.json', '2_examples/Q7_examples/example_4/Q7_result4_w5_t2.json') == True

def test_task8_example1():
    test_example1= Task8('2_examples/Q8_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q8_examples/example_1/people_small_1.csv', 3, 2, '2_examples/Q8_examples/example_1/people_connections_1.json', 2)
    test_example1.find_indirect_connections_fixed()
    test_example1.print_indirect_connections_fixed('Outputs/output_file_task8_example1.json')

    assert are_jsons_identical('Outputs/output_file_task8_example1.json', '2_examples/Q8_examples/example_1/Q8_example_1_w_3_threshold_2_fixed_length_2.json') == True

def test_task8_example2():
    test_example2= Task8('2_examples/Q8_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q8_examples/example_2/people_small_2.csv', 3, 2, '2_examples/Q8_examples/example_2/people_connections_2.json', 3)
    test_example2.find_indirect_connections_fixed()
    test_example2.print_indirect_connections_fixed('Outputs/output_file_task8_example2.json')

    assert are_jsons_identical('Outputs/output_file_task8_example2.json', '2_examples/Q8_examples/example_2/Q8_example_2_w_3_threshold_2_fixed_length_3.json') == True

def test_task8_example3():
    test_example3= Task8('2_examples/Q8_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', '2_examples/Q8_examples/example_3/people_small_3.csv', 3, 2, '2_examples/Q8_examples/example_3/people_connections_3.json', 8)
    test_example3.find_indirect_connections_fixed()
    test_example3.print_indirect_connections_fixed('Outputs/output_file_task8_example3.json')

    assert are_jsons_identical('Outputs/output_file_task8_example3.json', '2_examples/Q8_examples/example_3/Q8_example_3_w_3_threshold_2_fixed_length_8.json') == True

def test_task9_example1():
    test_example1 = Task9('2_examples/Q9_examples/example_1/sentences_small_1.csv', '1_data/REMOVEWORDS.csv', 1)
    test_example1.group_sentences_threshold()
    test_example1.print_grouped_sentences('Outputs/output_file_task9_example1.json')

    assert are_jsons_identical('Outputs/output_file_task9_example1.json', '2_examples/Q9_examples/example_1/Q9_result1.json') == True

def test_task9_example2():
    test_example2 = Task9('2_examples/Q9_examples/example_2/sentences_small_2.csv', '1_data/REMOVEWORDS.csv', 3)
    test_example2.group_sentences_threshold()
    test_example2.print_grouped_sentences('Outputs/output_file_task9_example2.json')

    assert are_jsons_identical('Outputs/output_file_task9_example2.json', '2_examples/Q9_examples/example_2/Q9_result2.json') == True

def test_task9_example3():
    test_example3 = Task9('2_examples/Q9_examples/example_3/sentences_small_3.csv', '1_data/REMOVEWORDS.csv', 6)
    test_example3.group_sentences_threshold()
    test_example3.print_grouped_sentences('Outputs/output_file_task9_example3.json')

    assert are_jsons_identical('Outputs/output_file_task9_example3.json', '2_examples/Q9_examples/example_3/Q9_result3.json') == True