import unittest
from section_lint import analyze

class UtilityTests(unittest.TestCase):
    def test_complete(self):
        result = analyze([{'heading': 'Experience', 'word_count': 10}, {'heading': 'Education', 'word_count': 10}, {'heading': 'Skills', 'word_count': 10}])
        self.assertEqual({k: result[k] for k in ['missing_required_sections', 'recognized_sections']}, {'missing_required_sections': [], 'recognized_sections': 3})

    def test_alias(self):
        result = analyze([{'heading': 'Work Experience', 'word_count': 10}, {'heading': 'Technical Skills', 'word_count': 10}])
        self.assertEqual({k: result[k] for k in ['missing_required_sections']}, {'missing_required_sections': ['education']})

    def test_duplicate(self):
        result = analyze([{'heading': 'Experience', 'word_count': 10}, {'heading': 'Employment', 'word_count': 10}])
        self.assertEqual({k: result[k] for k in ['duplicate_sections']}, {'duplicate_sections': ['experience']})

    def test_empty(self):
        result = analyze([{'heading': 'Skills', 'word_count': 0}])
        self.assertEqual({k: result[k] for k in ['empty_section_indices']}, {'empty_section_indices': [1]})

    def test_unknown(self):
        result = analyze([{'heading': 'Hobbies', 'word_count': 10}])
        self.assertEqual({k: result[k] for k in ['unknown_heading_indices']}, {'unknown_heading_indices': [1]})

    def test_unicode(self):
        result = analyze([{'heading': 'ＳＫＩＬＬＳ', 'word_count': 10}])
        self.assertEqual({k: result[k] for k in ['recognized_sections']}, {'recognized_sections': 1})

    def test_blank(self):
        result = analyze([])
        self.assertEqual({k: result[k] for k in ['missing_required_sections']}, {'missing_required_sections': ['education', 'experience', 'skills']})

    def test_bad_count(self):
        with self.assertRaises(ValueError):
            analyze([{'heading': 'Skills', 'word_count': True}])

    def test_control(self):
        with self.assertRaises(ValueError):
            analyze([{'heading': 'S\u200bkills', 'word_count': 10}])

    def test_whitespace(self):
        with self.assertRaises(ValueError):
            analyze([{'heading': '   ', 'word_count': 10}])

    def test_bad_shape(self):
        with self.assertRaises(ValueError):
            analyze([{'heading': 'Skills'}])

