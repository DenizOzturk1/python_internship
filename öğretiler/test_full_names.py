import unittest
from full_names import get_full_name

class NameTestCase(unittest.TestCase):
    def test_firs_last(self):
        full_name=get_full_name("janis","lee","dolphin")
        self.assertEqual(full_name,"janis lee dolphin")

    def test_middle(self):
        full_name= get_full_name("david","roth","lee")
        self.assertEqual(full_name,"david roth lee")

unittest.main()
