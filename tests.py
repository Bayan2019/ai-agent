import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file

class TestGetFilesInfo(unittest.TestCase):
    def setUp(self):
        self.function_files_info = get_files_info
        self.function_file_content = get_file_content
        self.function_write_file = write_file
        self.python = run_python_file

    def test_root(self):
        result = self.function_files_info("calculator", ".")
#         print("Result for current directory:")
# #         expected = """Result for current directory:
# #  - main.py: file_size=576 bytes, is_dir=False
# #  - tests.py: file_size=1343 bytes, is_dir=False
# #  - pkg: file_size=92 bytes, is_dir=True"""
        print(result)
#         # self.assertEqual(result, expected)

    def test_pkg(self):
        result = self.function_files_info("calculator", "pkg")
        print("Result for 'pkg' directory:")
# #         expected = """Result for 'pkg' directory:
# #  - calculator.py: file_size=1720 bytes, is_dir=False
# #  - render.py: file_size=753 bytes, is_dir=False"""
        print(result)
#         # self.assertEqual(result, expected)

    def test_unexisted(self):
        result = self.function_files_info("calculator", "/bin")
        print("Result for '/bin' directory:")
#     #     expected = """Result for '/bin' directory:
#     # Error: Cannot list "/bin" as it is outside the permitted working directory"""
        print(result)
#         # self.assertEqual(result, expected)

#     def test_not_in_cwd(self):
#         result = self.function_files_info("calculator", "../")
#         print("Result for '../' directory:")
#     #     expected = """Result for '../' directory:
#     # Error: Cannot list "../" as it is outside the permitted working directory"""
#         print(result)
#         # self.assertEqual(result, expected)

    # def test_lorem(self):
    #     result = self.function_file_content("calculator", "lorem.txt")
    #     print(result)

    def test_main(self):
        result = self.function_file_content("calculator", "main.py")
        print(result)

    def test_calculator(self):
        result = self.function_file_content("calculator", "pkg/calculator.py")
        # print("pkg")
        print(result)

    def test_bin(self):
        result = self.function_file_content("calculator", "/bin/cat")
        print(result)
        
    def test_not_exist(self):
        result = self.function_file_content("calculator", "pkg/does_not_exist.py")
        print(result)

    def test_write_lorem(self):
        result = self.function_write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(result)

    def test_write_morelorem(self):
        result = self.function_write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(result)

    def test_write_temp(self):
        result = self.function_write_file("calculator", "/tmp/temp.txt", "this shoul not be allowed")
        print(result)

    def test_python_main(self):
        result = self.python("calculator", "main.py")
        print(result)

    def test_python_main_args(self):
        result = self.python("calculator", "main.py", ["3 + 5"])
        print(result)

    def test_python_tests(self):
        result = self.python("calculator", "tests.py")
        print(result)

    def test_python_outside(self):
        result = self.python("calculator", "../main.py")
        print(result)

    def test_python_nonexistent(self):
        result = self.python("calculator", "nonexistent.py")
        print(result)


if __name__ == "__main__":
    unittest.main()