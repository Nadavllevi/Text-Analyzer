from preprocessing import Preprocessing
from counting_sequences import CountingSequences
from counting_person_mention import CountingPersonMention
from basic_search_engine import BasicSearchEngine
from context_of_people import ContextOfPeople
from direct_connection_people import DirectConnectionPeople
from indirect_connection_people import IndirectConnectionPeople
from group_sentences import GroupSentences


def test_preprocess_text1():
    # empty sentences and names.
    sentences = []
    remove_words = set()
    names = []
    other_names = []
    expected_output = ([], [])
    task = Preprocessing(sentences, names, other_names, remove_words)
    task.preprocess()
    assert (task.get_sentences(), task.get_names()) == expected_output

def test_preprocess_text2():
    # everyting is removed.
    sentences = ["the a an", "it is on"]
    remove_words = {"the", "a", "an", "it", "is", "on"}
    expected_output = []
    task = Preprocessing(sentences, None, None, remove_words)
    task.handle_sentences_file()
    assert task.get_sentences() == expected_output

def test_preprocess_text3():
    # couple of special characters.
    sentences = ["Hello!!!", "Mr. Dumbledore!!!"]
    remove_words = set()
    expected_output = [ ["hello"], ["mr", "dumbledore"] ]
    task = Preprocessing(sentences, None, None, remove_words)
    task.handle_sentences_file()
    assert task.get_sentences() == expected_output

def test_preprocess_text4():
    # lowercase and remove word.
    sentences = ["Harry, Ron and Hermione."]
    remove_words = {"and"}
    expected_output = [ ["harry", "ron", "hermione"] ]
    task = Preprocessing(sentences, None, None, remove_words)
    task.handle_sentences_file()
    assert task.get_sentences() == expected_output

def test_preprocess_text5():
    # remove multiple spaces.
    sentences = ["   Harry   Potter  is  here   "]
    remove_words = {"is"}
    expected_output = [ ["harry", "potter", "here"] ]
    task = Preprocessing(sentences, None, None, remove_words)
    task.handle_sentences_file()
    assert task.get_sentences() == expected_output

def test_preprocess_text6():
    # preprocess sentences and names.
    sentences = ["Harry Potter, also known as The Chosen One, was famous."]
    remove_words = {"as", "was"}
    names = ["bathilda bagshot", "harry potter", "hermione granger", "ron weasley"]
    other_names = ["batty", "the chosen one, scarhead", None, "ronnie"]
    expected_output = ([
        ["harry", "potter", "also", "known", "the", "chosen", "one", "famous"]
    ], [
        [["bathilda", "bagshot"], [["batty"]]],
        [["harry", "potter"], [['the', 'chosen', 'one'], ["scarhead"]]],
        [["hermione", "granger"], []],
        [["ron", "weasley"], [["ronnie"]]]
    ])
    task = Preprocessing(sentences, names, other_names, remove_words)
    task.preprocess()
    assert (task.get_sentences(), task.get_names()) == expected_output

def test_kseq_counter1():
    # empty sentences.
    sentences = []
    max_k = 3
    expected_output = [['1_seq',[]], ['2_seq',[]], ['3_seq',[]]]
    counter = CountingSequences(sentences, max_k)
    counter.compute_sequence_counts()
    assert counter.get_k_sequence_counts() == expected_output
    

def test_kseq_counter2():
    # single word sentences.
    sentences = [["harry"], ["snitch"], ["quidditch"]]
    max_k = 2
    expected_output = [['1_seq', [['harry', 1], ['quidditch', 1], ['snitch', 1]]], ['2_seq', []]]
    counter = CountingSequences(sentences, max_k)
    counter.compute_sequence_counts()
    assert counter.get_k_sequence_counts() == expected_output


def test_kseq_counter3():
    # regular example.
    sentences = [["harry", "caught", "snitch"], ["snitch", "flew", "away"], ["hermione", "snitch"]]
    max_k = 3
    expected_output = [
        ['1_seq', [['away', 1], ['caught', 1], ['flew', 1], ['harry', 1], ['hermione', 1], ['snitch', 3]]],
        ['2_seq', [['caught snitch', 1], ['flew away', 1], ['harry caught', 1], ['hermione snitch', 1], ['snitch flew', 1]]],
        ['3_seq', [['harry caught snitch', 1], ['snitch flew away', 1]]]
    ]
    counter = CountingSequences(sentences, max_k)
    counter.compute_sequence_counts()
    assert counter.get_k_sequence_counts() == expected_output

def test_kseq_counter4():
    # find until 5-sequence.
    sentences = [["harry", "caught", "the", "golden", "snitch"], ["the", "snitch", "flew", "away", "quickly"]]
    max_k = 5
    expected_output = [
        ['1_seq', [['away', 1], ['caught', 1], ['flew', 1], ['golden', 1], ['harry', 1], ['quickly', 1], ['snitch', 2], ['the', 2]]],
        ['2_seq', [['away quickly', 1],['caught the', 1], ['flew away', 1], ['golden snitch', 1], ['harry caught', 1], ['snitch flew', 1], ['the golden', 1], ['the snitch', 1]]],
        ['3_seq', [['caught the golden', 1], ['flew away quickly', 1], ['harry caught the', 1], ['snitch flew away', 1], ['the golden snitch', 1], ['the snitch flew', 1]]],
        ['4_seq', [['caught the golden snitch', 1], ['harry caught the golden', 1], ['snitch flew away quickly', 1], ['the snitch flew away', 1]]],
        ['5_seq', [['harry caught the golden snitch', 1], ['the snitch flew away quickly', 1]]]
    ]
    counter = CountingSequences(sentences, max_k)
    counter.compute_sequence_counts()
    assert counter.get_k_sequence_counts() == expected_output
    
def test_person_mentions1():
    # empty sentences list.
    sentences = []
    names = [[["harry", "potter"],[['the','chosen','one']]], [["hermione", "granger"],[['brightest','witch']]]]
    expected_output = []
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output
    
def test_person_mentions2():
    # only first name mention.
    sentences = [["harry", "caught", "snitch"], ["snitch", "flew", "away"], ["hermione", "snitch"]]
    names = [[["harry", "potter"],[["the", "chosen", "one"]]], [["hermione", "granger"],[["brightest", "witch"]]]]
    expected_output = [["harry potter", 1], ["hermione granger", 1]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output
    
test_person_mentions2()
def test_person_mentions3():
    # name and nickname.
    sentences = [["harry", "caught", "snitch"], ["the", "chosen", "one", "flew", "away"], ["hermione", "snitch"]]
    names = [[["harry", "potter"],[["the", "chosen", "one"]]], [["hermione", "granger"],[["brightest", "witch"]]]]
    expected_output = [["harry potter", 2], ["hermione granger", 1]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions4():
    # couple times full name.
    sentences = [["harry", "potter", "harry", "potter", "snitch"]]
    names = [[["harry", "potter"],[["the", "chosen", "one"]]]]
    expected_output = [["harry potter", 4]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions5():
    # couple times nickname.
    sentences = [["the", "chosen", "one", "snitch", "the", "chosen", "one"]]
    names = [[["harry", "potter"],[["the", "chosen", "one"]]]]
    expected_output = [["harry potter", 2]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions6():
    # part of name mention.
    sentences = [["harry", "snitch"], ["potter", "flew"]]
    names = [[["harry", "potter"],[["the", "chosen", "one"]]]]
    expected_output = [["harry potter", 2]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions7():
    # two different first names.
    sentences = [["harry", "snape"]]
    names = [[["harry", "potter"],[["the", "chosen", "one"]]], [["severus", "snape"], [["half-blood", "prince"]]]]
    expected_output = [["harry potter", 1], ["severus snape", 1]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions9():
    # another part of name and surname mention.
    sentences = [["harry", "potter", "harry"]]
    names = [[["harry", "potter"],[]]]
    expected_output = [["harry potter", 3]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions10():
    # name with more than two words in main name.
    sentences = [["james", "went", "to", "school"], ["he", "was", "called", "brando"]]
    names = [[["james", "potter", "brando"],[]]]
    expected_output = [["james potter brando", 2]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions11():
    # nickname must be exact matched.
    sentences = [["wendell", "went", "to", "school"], ["wendell", "wilkins", "went", "to", "school"]]
    names = [[["someone"],[['wendell', 'wilkins']]]]
    expected_output = [["someone", 1]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions12():
    # nickname must be consecutive.
    sentences = [["wendell", "went", "to", "school", "and", "met", "wilkins", "there"]]
    names = [[["someone"],[['wendell', 'wilkins']]]]
    expected_output = []
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions13():
    # nickname with valid consecutive match and main name.
    sentences = [["harry", "potter", "was", "chosen", "wizard"]]
    names = [[["harry", "potter"],[["chosen"]]]]
    expected_output = [["harry potter", 3]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions14():
    # nickname must appear fully but main name only partially.
    sentences = [["harry", "potter", "was", "chosen", "by", "his", "peers"]]
    names = [[["harry", "potter"],[["chosen", "wizard"]]]]
    expected_output = [["harry potter", 2]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_person_mentions15():
    # nickname include part of first name.
    sentences = [["harry", "potter", "was", "chosen", "by", "his", "peers"]]
    names = [[["harry", "potter"],[["potter"]]]]
    expected_output = [["harry potter", 2]]
    counter = CountingPersonMention(sentences, names)
    counter.count_persons_mention()
    assert counter.get_persons_mention() == expected_output

def test_search_engine1():
    # empty sentences list.
    sentences = []
    search_kseq = [["harry", "snitch"]]
    expected_output = []
    engine = BasicSearchEngine(sentences, search_kseq)
    engine.search(search_kseq)
    assert engine.get_search_result() == expected_output

def test_search_engine2():
    # single k-seq.
    sentences = [["harry", "caught", "snitch"], ["snitch", "flew", "away"], ["hermione", "snitch"]]
    search_kseq = [["snitch"]]
    expected_output = [["snitch", [["harry", "caught", "snitch"], ["hermione", "snitch"], ["snitch", "flew", "away"]]]]
    engine = BasicSearchEngine(sentences, search_kseq)
    engine.search(search_kseq)
    assert engine.get_search_result() == expected_output

def test_search_engine3():
    # multiple k-seq match.
    sentences = [["harry", "caught", "snitch"], ["snitch", "flew", "away"], ["hermione", "snitch"]]
    search_kseq = [['harry', 'caught',], ['snitch']]
    expected_output = [["harry caught", [["harry", "caught", "snitch"]]], ["snitch", [["harry", "caught", "snitch"], ["hermione", "snitch"], ["snitch", "flew", "away"]]]]
    engine = BasicSearchEngine(sentences, search_kseq)
    engine.search(search_kseq)
    assert engine.get_search_result() == expected_output

def test_search_engine4():
    # no matches.
    sentences = [["harry", "caught", "snitch"], ["snitch", "flew", "away"], ["hermione", "snitch"]]
    search_kseq = [["quidditch"]]
    expected_output = []
    engine = BasicSearchEngine(sentences, search_kseq)
    engine.search(search_kseq)
    assert engine.get_search_result() == expected_output

def test_search_engine5():
    # words appear separately in different sentences.
    sentences = [["harry", "caught", "the", "golden", "snitch"], ["the", "snitch", "flew", "away"], ["hermione", "snitch"]]
    search_kseq = [['the', 'snitch']]
    expected_output = [["the snitch", [["the", "snitch", "flew", "away"]]]]
    engine = BasicSearchEngine(sentences, search_kseq)
    engine.search(search_kseq)
    print(engine.get_search_result())
    assert engine.get_search_result() == expected_output

def test_search_engine6():
    # sequence continues in another sentence, and ordered inverse.
    sentences = [["snitch", "harry", "caught", "snitch"], ["harry", "snitch", "flew", "away"]]
    search_kseq = [['snitch', 'harry']]
    expected_output = [["snitch harry", [["snitch", "harry", "caught", "snitch"]]]]
    engine = BasicSearchEngine(sentences, search_kseq)
    engine.search(search_kseq)
    assert engine.get_search_result() == expected_output

def test_search_engine7():
    # empty sentences list.
    sentences = [["harry", "is", "the", "best"]]
    search_kseq = [[]]
    expected_output = []
    engine = BasicSearchEngine(sentences, search_kseq)
    engine.search(search_kseq)
    assert engine.get_search_result() == expected_output

def test_context_kseq1():
    # no people mentioned in any sentence.
    sentences = [["the", "snitch", "flew", "away"], ["a", "wizard", "cast", "a", "spell"]]
    names = [[["harry", "potter"], [["the", "chosen", "one"]]], [["hermione", "granger"], [["brightest", "witch"]]]]
    max_k = 3
    expected_output = []
    task = ContextOfPeople(sentences, names, max_k)
    task.prepare_Kseq_dict()
    assert task.get_k_sequence() == expected_output

def test_context_kseq2():
    # person appears with 1-seq and 2-seq mentions.
    sentences = [["harry", "caught", "snitch"], ["brightest", "witch", "read", "book"]]
    names = [[["harry", "potter"], [["the", "chosen", "one"]]], [["hermione", "granger"], [["brightest", "witch"]]]]
    max_k = 2
    expected_output = [['harry potter', [['caught'], ['caught', 'snitch'], ['harry'], ['harry', 'caught'], ['snitch']]],
                        ['hermione granger', [['book'], ['brightest'], ['brightest', 'witch'], ['read'], ['read', 'book'], ['witch'], ['witch', 'read']]]]
    task = ContextOfPeople(sentences, names, max_k)
    task.prepare_Kseq_dict()
    assert task.get_k_sequence() == expected_output

test_context_kseq2()
def test_context_kseq3():
    # half name appears, and half nickname appears.
    sentences = [["harry", "flew", "on", "a", "broom"], ["chosen", "one", "flew", "on", "a", "broom"]]
    names = [[["harry", "potter"], [["the", "chosen", "one"]]]]
    max_k = 3
    expected_output = [["harry potter", [['a'], ['a', 'broom'], ['broom'], ['flew'], ['flew', 'on'], ['flew', 'on', 'a'], ['harry'], ['harry', 'flew'], ['harry', 'flew', 'on'], ['on'], ['on', 'a'], ['on', 'a', 'broom']]]]
    task = ContextOfPeople(sentences, names, max_k)
    task.prepare_Kseq_dict()
    assert task.get_k_sequence() == expected_output

def test_context_kseq4():
    # Nickname appears and 5 as the N value.
    sentences = [["the", "chosen", "one", "saved", "the", "day"], ["not", "funny", "chosen"], ["one", "saved", "the", "day"]]
    names = [[["harry", "potter"], [["the", "chosen", "one"]]]]
    max_k = 5
    expected_output = [["harry potter", [['chosen'], ['chosen', 'one'], ['chosen', 'one', 'saved'], ['chosen', 'one', 'saved', 'the'], ['chosen', 'one', 'saved', 'the', 'day'], ['day'], ['one'], ['one', 'saved'], ['one', 'saved', 'the'], ['one', 'saved', 'the', 'day'], ['saved'], ['saved', 'the'], ['saved', 'the', 'day'], ['the'], ['the', 'chosen'], ['the', 'chosen', 'one'], ['the', 'chosen', 'one', 'saved'], ['the', 'chosen', 'one', 'saved', 'the'], ['the', 'day']]]]
    task = ContextOfPeople(sentences, names, max_k)
    task.prepare_Kseq_dict()
    assert task.get_k_sequence() == expected_output

def test_context_kseq4():
    # empty name appears.
    sentences = [["harry", "flew", "on", "a", "broom"], ["chosen", "one", "flew", "on", "a", "broom"]]
    names = [[["harry", "potter"], [["the", "chosen", "one"]]],[[],[[]]]]
    max_k = 3
    expected_output = [["harry potter", [['a'], ['a', 'broom'], ['broom'], ['flew'], ['flew', 'on'], ['flew', 'on', 'a'], ['harry'], ['harry', 'flew'], ['harry', 'flew', 'on'], ['on'], ['on', 'a'], ['on', 'a', 'broom']]]]
    task = ContextOfPeople(sentences, names, max_k)
    task.prepare_Kseq_dict()
    assert task.get_k_sequence() == expected_output

def test_context_kseq5():
    # empty name appears.
    sentences = [["harry", "flew", "on", "a", "broom"], ["chosen", "one", "flew", "on", "a", "broom"]]
    names = [[["harry", "potter"], [["the", "chosen", "one"]]],[]]
    max_k = 3
    expected_output = [["harry potter", [['a'], ['a', 'broom'], ['broom'], ['flew'], ['flew', 'on'], ['flew', 'on', 'a'], ['harry'], ['harry', 'flew'], ['harry', 'flew', 'on'], ['on'], ['on', 'a'], ['on', 'a', 'broom']]]]
    task = ContextOfPeople(sentences, names, max_k)
    task.prepare_Kseq_dict()
    assert task.get_k_sequence() == expected_output

def test_direct_connections1():
    # no connections.
    sentences = [["harry", "flew", "on", "a", "broom"], ["ron", "played", "chess"], ["hermione", "read", "book"]]
    names = [[["harry", "potter"], []], [["ron", "weasley"], []], [["hermione", "granger"], []]]
    window_size = 2
    threshold = 2
    expected_output = []
    task = DirectConnectionPeople(sentences, names, window_size, threshold)
    assert task.find_direct_connections() == expected_output

def test_direct_connections2():
    # two people.
    sentences = [["harry", "talked", "to", "ron"], ["ron", "helped", "hermione"], ["harry", "helped", "hermione"]]
    names = [[["harry", "potter"], []], [["ron", "weasley"], []], [["hermione", "granger"], []]]
    window_size = 2
    threshold = 1
    expected_output = [[['harry', 'potter'], ['hermione', 'granger']], [['harry', 'potter'], ['ron', 'weasley']], [['hermione', 'granger'], ['ron', 'weasley']]]
    task = DirectConnectionPeople(sentences, names, window_size, threshold)
    assert task.find_direct_connections() == expected_output

def test_direct_connections3():
    # multiple mentions of one name.
    sentences = [["harry", "harry", "ron", "ron"], ["neville", "hermione", "ron"]]
    names = [[["harry", "potter"], []], [["ron", "weasley"], []], [["hermione", "granger"], []]]
    window_size = 2
    threshold = 2
    expected_output = []
    task = DirectConnectionPeople(sentences, names, window_size, threshold)
    assert task.find_direct_connections() == expected_output

def test_direct_connections4():
    # higher threshold.
    sentences = [["harry", "talked", "to", "ron"], ["ron", "helped", "hermione"], ["hagrid", "helped", "hermione"], ["ron", "met", "harry"]]
    names = [[["harry", "potter"], []], [["ron", "weasley"], []], [["hermione", "granger"], []]]
    window_size = 2
    threshold = 3
    expected_output = [[['hermione', 'granger'], ['ron', 'weasley']]]
    task = DirectConnectionPeople(sentences, names, window_size, threshold)
    task.find_direct_connections()
    assert task.find_direct_connections() == expected_output

def test_direct_connections5():
    # connected by other names.
    sentences = [["the", "chosen", "one", "met", "ron"], ["ron", "helped", "weatherby"]]
    names = [[["harry", "potter"], [["the", "chosen", "one"]]], [["ron", "weasley"], []], [["percy", "weasley"], [["weatherby"]]]]
    window_size = 2
    threshold = 1
    expected_output = [[['harry', 'potter'], ['percy', 'weasley']], [['harry', 'potter'], ['ron', 'weasley']], [['percy', 'weasley'], ['ron', 'weasley']]]
    task = DirectConnectionPeople(sentences, names, window_size, threshold)
    assert task.find_direct_connections() == expected_output

def test_direct_connections6():
    # empty sentences.
    sentences = []
    names = [[["harry", "potter"], [["the", "chosen", "one"]]], [["ron", "weasley"], []], [["percy", "weasley"], [["weatherby"]]]]
    window_size = 2
    threshold = 1
    expected_output = []
    task = DirectConnectionPeople(sentences, names, window_size, threshold)
    assert task.find_direct_connections() == expected_output

def test_direct_connections7():
    # empty names.
    sentences = [["the", "chosen", "one", "met", "ron"], ["ron", "helped", "weatherby"]]
    names = [[[], [[]]]]
    window_size = 2
    threshold = 1
    expected_output = []
    task = DirectConnectionPeople(sentences, names, window_size, threshold)
    assert task.find_direct_connections() == expected_output

def test_indirect_connections1():
    # no indirect connections.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['hermione', 'granger'], ['percy', 'weasley']]]
    person_pairs = [["harry potter", "hermione granger"], ["ron weasley", "percy weasley"]]
    max_distance = 2
    expected_output = [["harry potter", "hermione granger", False], ["percy weasley", "ron weasley", False]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, max_distance) == expected_output

def test_indirect_connections2():
    # directly connected also indirectly connected.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['ron', 'weasley'], ['hermione', 'granger']]]
    person_pairs = [["harry potter", "ron weasley"], ["ron weasley", "hermione granger"]]
    max_distance = 1
    expected_output = [["harry potter", "ron weasley", True], ["hermione granger", "ron weasley", True]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, max_distance) == expected_output

def test_indirect_connections3():
    # basic indirect connection.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['ron', 'weasley'], ['hermione', 'granger']]]
    person_pairs = [["harry potter", "hermione granger"]]
    max_distance = 2
    expected_output = [["harry potter", "hermione granger", True]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, max_distance) == expected_output

def test_indirect_connections4():
    # indirect connection requiring more than one step.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['ron', 'weasley'], ['hagrid']], [['hagrid'], ['hermione', 'granger']], [['hermione', 'granger'], ['percy', 'weasley']]]
    person_pairs = [["harry potter", "percy weasley"]]
    max_distance = 3
    expected_output = [["harry potter", "percy weasley", True]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, max_distance) == expected_output

def test_indirect_connections5():
    # indirect connection requiring more than max_distance steps.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['ron', 'weasley'], ['hagrid']], [['hagrid'], ['hermione', 'granger']], [['hermione', 'granger'], ['percy', 'weasley']]]
    person_pairs = [["harry potter", "percy weasley"]]
    max_distance = 2
    expected_output = [["harry potter", "percy weasley", False]]
    task = IndirectConnectionPeople(graph)
    task.indirect_connections(person_pairs, max_distance)
    assert task.indirect_connections(person_pairs, max_distance) == expected_output

def test_indirect_connections6():
    # empty graph.
    graph = []
    person_pairs = [["harry potter", "percy weasley"]]
    max_distance = 2
    expected_output = [["harry potter", "percy weasley", False]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, max_distance) == expected_output

def test_indirect_connections7():
    # empty person pairs.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['ron', 'weasley'], ['hermione', 'granger']], [['hermione', 'granger'], ['percy', 'weasley']]]
    person_pairs = []
    max_distance = 2
    expected_output = []
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, max_distance) == expected_output

def test_fixed_length_paths1():
    # no connection in fixed length.
    graph = [[['harry', 'potter'], ['draco', 'malfoy']], [['hermione', 'granger'], ['draco', 'malfoy']]]
    person_pairs = [["harry potter", "draco malfoy"]]
    path_length = 2
    expected_output = [["draco malfoy", "harry potter", False]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, path_length, True) == expected_output

def test_fixed_length_paths2():
    # reversed connection in length 1.
    graph = [[['ron', 'weasley'], ['harry', 'potter']], [['ron', 'weasley'], ['hermione', 'granger']]]
    person_pairs = [["harry potter", "ron weasley"]]
    path_length = 1
    expected_output = [["harry potter", "ron weasley", True]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, path_length, True) == expected_output

def test_fixed_length_paths3():
    # reversed connection in length 2.
    graph = [[['ron', 'weasley'], ['harry', 'potter']], [['hermione', 'granger'], ['ron', 'weasley']]]
    person_pairs = [["harry potter", "hermione granger"]]
    path_length = 2
    expected_output = [["harry potter", "hermione granger", True]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, path_length, True) == expected_output

def test_fixed_length_paths4():
    # connection exist in lower length but not exactly.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['ron', 'weasley'], ['hermione', 'granger']], [['hermione', 'granger'], ['percy', 'weasley']]]
    person_pairs = [["harry potter", "percy weasley"]]
    path_length = 4
    expected_output = [["harry potter", "percy weasley", False]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, path_length, True) == expected_output

def test_fixed_length_paths5():
    # connection exist in higher length.
    graph = [[['harry', 'potter'], ['ron', 'weasley']], [['ron', 'weasley'], ['hermione', 'granger']], [['hermione', 'granger'], ['percy', 'weasley']]]
    person_pairs = [["harry potter", "percy weasley"]]
    path_length = 2
    expected_output = [["harry potter", "percy weasley", False]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, path_length, True) == expected_output

def test_fixed_length_paths6():
    # empty graph.
    graph = []
    person_pairs = [["harry potter", "percy weasley"]]
    max_distance = 2
    expected_output = [["harry potter", "percy weasley", False]]
    task = IndirectConnectionPeople(graph)
    assert task.indirect_connections(person_pairs, max_distance, True) == expected_output

def test_group_sentences1():
    # no shared words.
    sentences = [["harry", "potter", "wizard"], ["ron", "weasley", "chess"], ["hermione", "granger", "books"]]
    threshold = 2
    expected_output = [["Group 1", [["harry", "potter", "wizard"]]], ["Group 2", [["hermione", "granger", "books"]]], ["Group 3", [["ron", "weasley", "chess"]]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output

def test_group_sentences2():
    # sentence share less words than threshold.
    sentences = [["harry", "potter", "wizard"], ["harry", "wizard", "magic"], ["ron", "harry", "chess"]]
    threshold = 2
    expected_output = [["Group 1", [["ron", "harry", "chess"]]], ["Group 2", [["harry", "potter", "wizard"], ["harry", "wizard", "magic"]]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    print(task.get_final_output())
    assert task.get_final_output() == expected_output

def test_group_sentences3():
    # one connected group.
    sentences = [["harry", "potter", "wizard"], ["potter", "wizard", "spell"], ["wizard", "spell", "chess"]]
    threshold = 2
    expected_output = [["Group 1", [["harry", "potter", "wizard"], ["potter", "wizard", "spell"], ["wizard", "spell", "chess"]]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output

def test_group_sentences4():
    # threshold too high, sorting groups alpabetically.
    sentences = [["harry", "potter", "wizard"], ["harry", "potter", "chess"], ["harry", "granger", "books"]]
    threshold = 3
    expected_output = [["Group 1", [["harry", "granger", "books"]]], ["Group 2", [["harry", "potter", "chess"]]], ["Group 3", [["harry", "potter", "wizard"]]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output

def test_group_sentences5():
    # sorting withing groups and sorting groups.
    sentences = [["harry", "wizard", "spell"], ["harry", "potter", "wizard"], ["ron", "weasley", "chess"], ["granger", "books", "spell"]]
    threshold = 2
    expected_output = [["Group 1", [["granger", "books", "spell"]]], ["Group 2", [["ron", "weasley", "chess"]]], ["Group 3", [["harry", "potter", "wizard"], ["harry", "wizard", "spell"]]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output

def test_group_sentences6():
    # empty sentences list.
    sentences = []
    threshold = 2
    expected_output = []
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output

def test_group_sentences7():
    # different groups with couple sentences.
    sentences = [["harry", "potter", "wizard"], ["harry", "wizard", "spell"], ["ron", "weasley", "chess"], ["granger", "books", "spell"], ["voldemort", "dark", "arts"], ["dumbledore", "wise", "light"], ["harry", "spell", "light"], ["weasley", "chess", "strategy"]]
    threshold = 2
    expected_output = [["Group 1", [["dumbledore", "wise", "light"]]], ["Group 2", [["granger", "books", "spell"]]], ["Group 3", [["voldemort", "dark", "arts"]]], ["Group 4", [["ron", "weasley", "chess"], ["weasley", "chess", "strategy"]]], ["Group 5", [["harry", "potter", "wizard"], ["harry", "spell", "light"], ["harry", "wizard", "spell"]]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output

def test_group_sentences8():
    # higher threshold, different groups with couple sentences.
    sentences = [["harry", "potter", "magic", "wiser", "than", "dumbledore"], ["ron", "weasley", "strategy", "is", "to", "destroy"], ["hermione", "granger", "books"], ["dumbledore", "magic", "wiser"], ["snape", "potions", "dark"], ["voldemort", "dark", "evil"], ["hermione", "knowledge", "power"], ["weasley", "strategy", "planning", "destroy"]]
    threshold = 3
    expected_output = [["Group 1", [["hermione", "granger", "books"]]], ["Group 2", [["hermione", "knowledge", "power"]]], ["Group 3", [["snape", "potions", "dark"]]], ["Group 4", [["voldemort", "dark", "evil"]]], ["Group 5", [["dumbledore", "magic", "wiser"], ["harry", "potter", "magic", "wiser", "than", "dumbledore"]]], ["Group 6", [["ron", "weasley", "strategy", "is", "to", "destroy"], ["weasley", "strategy", "planning", "destroy"]]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output

def test_group_sentences9():
    # challenging example.
    sentences = [
        ["harry", "potter", "magic", "spell", "adventure"], ["magic", "weasley", "spell", "harry", "potter"],
        ["hermione", "granger", "books", "spell", "magic", "adventure", "weasley"], ["dumbledore", "light", "wisdom", "mentor", "guide"],
        ["snape", "potions", "light", "dark", "knowledge"], ["voldemort", "dark", "knowledge", "light", "posions", "wisdom", "guide", "and", "mentor", "snape"],
        ["lupin", "werewolf", "moon", "night", "hunt", "posions", "wisdom", "snape"], ["dark", "lord", "fear", "curse", "magic"],
        ["harry", "spell", "dark", "lord", "curse", "magic"], ["ronnie", "weasley", "team", "spell", "magic", "strategy", "bravery", "loyalty"],
        ["hermione", "granger", "intellect", "books", "magic"], ["potter", "boy", "spell", "wand", "courage"],
        ["weasley", "family", "loyalty", "humor", "bravery"], ["dumbledore", "spell", "wisdom", "light", "hope"]
    ]
    threshold = 4
    expected_output = [['Group 1', [['dumbledore', 'spell', 'wisdom', 'light', 'hope']]],
                        ['Group 2', [['lupin', 'werewolf', 'moon', 'night', 'hunt', 'posions', 'wisdom', 'snape']]],
                        ['Group 3', [['potter', 'boy', 'spell', 'wand', 'courage']]], 
                        ['Group 4', [['ronnie', 'weasley', 'team', 'spell', 'magic', 'strategy', 'bravery', 'loyalty']]],
                        ['Group 5', [['weasley', 'family', 'loyalty', 'humor', 'bravery']]], 
                        ['Group 6', [['dark', 'lord', 'fear', 'curse', 'magic'], ['harry', 'spell', 'dark', 'lord', 'curse', 'magic']]], 
                        ['Group 7', [['harry', 'potter', 'magic', 'spell', 'adventure'], ['magic', 'weasley', 'spell', 'harry', 'potter']]], 
                        ['Group 8', [['hermione', 'granger', 'books', 'spell', 'magic', 'adventure', 'weasley'], ['hermione', 'granger', 'intellect', 'books', 'magic']]],
                        ['Group 9', [['dumbledore', 'light', 'wisdom', 'mentor', 'guide'], ['snape', 'potions', 'light', 'dark', 'knowledge'], ['voldemort', 'dark', 'knowledge', 'light', 'posions', 'wisdom', 'guide', 'and', 'mentor', 'snape']]]]
    task = GroupSentences(sentences, threshold)
    task.group_sentences()
    task.print_final_output()
    assert task.get_final_output() == expected_output