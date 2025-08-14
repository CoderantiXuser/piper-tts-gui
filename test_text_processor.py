import unittest
import os
import json
from piperui import TextProcessorEngine

class TestTextProcessorEngine(unittest.TestCase):

    def setUp(self):
        self.processor_full = TextProcessorEngine(rules_file_path='rules_definitions.json')

    def test_newline_normalization(self):
        text1 = "First line\nSecond line"
        expected1 = "First line. Second line"
        self.assertEqual(self.processor_full._normalize_newlines(text1), expected1)

        text2 = "- Item one\n- Item two"
        expected2 = "- Item one. - Item two"
        self.assertEqual(self.processor_full._normalize_newlines(text2), expected2)

    def test_filepath_removal(self):
        text1 = "a /home/user/file.txt b"
        expected1 = "a  b"
        self.assertEqual(self.processor_full(text1).strip(), expected1.strip())

        text2 = "a C:\\Users\\A_User\\r.docx b"
        expected2 = "a  b"
        self.assertEqual(self.processor_full(text2).strip(), expected2.strip())

        text3 = "a ../../file.sh b"
        expected3 = "a  b"
        self.assertEqual(self.processor_full(text3).strip(), expected3.strip())

        text4 = "a http://example.com/res b"
        expected4 = "a  b"
        self.assertEqual(self.processor_full(text4).strip(), expected4.strip())

        text5 = "This is a sentence, not a path."
        expected5 = "This is a sentence, not a path."
        self.assertEqual(self.processor_full(text5).strip(), expected5.strip())

if __name__ == '__main__':
    unittest.main()
