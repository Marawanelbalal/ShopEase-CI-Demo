
from core.csv_reader import CSVReader


def test_csv_reader_is_singleton():

    reader1 = CSVReader()
    reader2 = CSVReader()

    assert reader1 is reader2


def test_all_instances_are_the_same():

    reader1 = CSVReader()
    reader2 = CSVReader()
    reader3 = CSVReader()

    assert reader1 is reader2
    assert reader2 is reader3


def test_csv_reader_has_read_file_method():

    reader = CSVReader()

    assert callable(reader.read_file)
