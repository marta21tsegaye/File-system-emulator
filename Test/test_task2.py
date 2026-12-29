
import unittest
from core.path_utils import normalize


class TestPathNormalization(unittest.TestCase):

    def test_relative_path(self):
        self.assertEqual(
            normalize("/home", "documents"),
            "/home/documents"
        )

    def test_absolute_path(self):
        self.assertEqual(
            normalize("/home", "/pictures"),
            "/pictures"
        )

    def test_current_directory(self):
        self.assertEqual(
            normalize("/home/docs", "."),
            "/home/docs"
        )

    def test_parent_directory(self):
        self.assertEqual(
            normalize("/home/docs", ".."),
            "/home"
        )

    def test_multiple_parent_directories(self):
        self.assertEqual(
            normalize("/home/docs", "../../music"),
            "/music"
        )

    def test_repeated_slashes(self):
        self.assertEqual(
            normalize("/home", "documents//notes.txt"),
            "/home/documents/notes.txt"
        )


if __name__ == "__main__":
    unittest.main()