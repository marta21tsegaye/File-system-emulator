
import unittest
from core.filesystem import FileSystem


class TestFileSystem(unittest.TestCase):

    def setUp(self):
        # Create a fresh file system before every test
        self.fs = FileSystem()

    def test_mkdir(self):
        self.fs.mkdir("/home")

        self.assertIn("home", self.fs.root.children)

    def test_touch(self):
        self.fs.mkdir("/home")
        self.fs.touch("/home/notes.txt")

        self.assertIn(
            "notes.txt",
            self.fs.resolve("/home").children
        )

    def test_write_and_cat(self):
        self.fs.touch("/notes.txt")
        self.fs.write("/notes.txt", "Hello World")

        self.assertEqual(
            self.fs.cat("/notes.txt"),
            "Hello World"
        )

    def test_ls_alphabetical(self):
        self.fs.mkdir("/home")
        self.fs.touch("/home/zebra.txt")
        self.fs.touch("/home/apple.txt")
        self.fs.touch("/home/banana.txt")

        self.assertEqual(
            self.fs.ls("/home"),
            ["apple.txt", "banana.txt", "zebra.txt"]
        )

    def test_rm_non_empty_directory(self):
        self.fs.mkdir("/home")
        self.fs.touch("/home/notes.txt")

        with self.assertRaises(ValueError):
            self.fs.rm("/home")

        # Verify that nothing was deleted
        self.assertIn("home", self.fs.root.children)
        self.assertIn("notes.txt", self.fs.resolve("/home").children)

    def test_duplicate_name(self):
        self.fs.mkdir("/home")

        with self.assertRaises(ValueError):
            self.fs.mkdir("/home")


if __name__ == "__main__":
    unittest.main()