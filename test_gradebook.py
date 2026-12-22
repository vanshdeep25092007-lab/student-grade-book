
"""test_gradebook.py: unit tests for gradebook.py."""

import tempfile
import unittest
from pathlib import Path

from gradebook import Course, GradeBook, Student, grade_for


class GradeTests(unittest.TestCase):

    # Existing test 1
    def test_90_is_a_plus(self):
        self.assertEqual(grade_for(90), 'A+')

    # Existing test 2
    def test_average_of_three(self):
        student = Student('R01', 'Test Student')

        for code, mark in [('DS', 80), ('DB', 90), ('OS', 85)]:
            student.add_mark(code, mark)

        self.assertEqual(student.average(), 85.0)

    # New test 3
    def test_grade_for_80(self):
        self.assertEqual(grade_for(80), 'A')

    # New test 4
    def test_student_grade(self):
        student = Student('R02', 'Rahul')
        student.add_mark('PY', 95)

        self.assertEqual(student.grade(), 'A+')

    # New test 5
    def test_invalid_mark(self):
        student = Student('R03', 'Aman')

        with self.assertRaises(ValueError):
            student.add_mark('PY', 101)

    # New test 6
    def test_course_enrolment_and_average(self):
        student1 = Student('R04', 'Aman')
        student2 = Student('R05', 'Ravi')

        course = Course('PY', 'Python')
        course.enrol(student1)
        course.enrol(student2)

        course.add_mark('R04', 80)
        course.add_mark('R05', 90)

        self.assertEqual(course.average(), 85.0)

    # New test 7
    def test_json_save_and_load(self):
        book = GradeBook('Test Grade Book')

        student = Student('R06', 'Karan')
        student.add_mark('PY', 90)

        book.add_student(student)

        course = Course('PY', 'Python')
        course.enrol(student)
        book.add_course(course)

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / 'gradebook.json'

            book.save(path)
            loaded_book = GradeBook.load(path)

            self.assertEqual(
                loaded_book.to_dict(),
                book.to_dict()
            )


if __name__ == '__main__':
    unittest.main()
