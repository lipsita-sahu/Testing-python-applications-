
from student_manager import StudentManager
import pytest 


def test_add_student():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    student = manager.get_student(1)

    assert student == {
        "id": 1,
        "name": "Alice",
        "marks": 90
    }



def test_get_nonexistent_student():
    manager = StudentManager()

    assert manager.get_student(100) is None


def test_update_student():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    manager.update_student(1, name="Alice S", marks=95)

    student = manager.get_student(1)

    assert student["name"] == "Alice S"
    assert student["marks"] == 95


def test_delete_student():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    manager.delete_student(1)

    assert manager.get_student(1) is None


def test_list_students():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)
    manager.add_student(2, "DEF", 85)

    assert len(manager.list_students()) == 2



def test_duplicate_student_id():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    with pytest.raises(ValueError):
        manager.add_student(1, "Rahul", 85)


def test_empty_student_name():
    manager = StudentManager()

    with pytest.raises(ValueError):
        manager.add_student(2, "", 80)


def test_invalid_marks():
    manager = StudentManager()

    with pytest.raises(ValueError):
        manager.add_student(3, "Rahul", 120)


def test_negative_marks():
    manager = StudentManager()

    with pytest.raises(ValueError):
        manager.add_student(4, "Anu", -10)


def test_update_nonexistent_student():
    manager = StudentManager()

    with pytest.raises(KeyError):
        manager.update_student(100, name="New Name")


def test_delete_nonexistent_student():
    manager = StudentManager()

    with pytest.raises(KeyError):
        manager.delete_student(100)


def test_student_workflow():
    manager = StudentManager()

    manager.add_student(1, "Alice", 90)
    manager.update_student(1, marks=95)

    student = manager.get_student(1)

    assert student["marks"] == 95

    manager.delete_student(1)

    assert manager.get_student(1) is None

def test_invalid_student_id():
    manager = StudentManager()

    with pytest.raises(ValueError):
        manager.add_student(-1, "Alice", 90)


def test_invalid_student_id_type():
    manager = StudentManager()

    with pytest.raises(ValueError):
        manager.add_student("Alice", "Alice", 90)


def test_update_with_empty_name():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    with pytest.raises(ValueError):
        manager.update_student(1, name="")


def test_update_with_invalid_marks():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    with pytest.raises(ValueError):
        manager.update_student(1, marks=150)


def test_update_preserves_unchanged_fields():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    manager.update_student(1, marks=95)

    student = manager.get_student(1)

    assert student["name"] == "Alice"
    assert student["marks"] == 95
def test_search_student_by_name():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)
    manager.add_student(2, "Rahul", 85)

    result = manager.search_student("Alice")

    assert len(result) == 1
    assert result[0]["id"] == 1


def test_calculate_average_marks():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)
    manager.add_student(2, "Rahul", 80)

    assert manager.calculate_average() == 85


def test_average_with_no_students():
    manager = StudentManager()

    assert manager.calculate_average() == 0


def test_sort_students_by_marks():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)
    manager.add_student(2, "Rahul", 75)
    manager.add_student(3, "Anu", 95)

    result = manager.sort_by_marks()

    assert [s["marks"] for s in result] == [95, 90, 75]

def test_search_is_case_insensitive():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    result = manager.search_student("Alice")

    assert len(result) == 1


def test_search_no_match():
    manager = StudentManager()
    manager.add_student(1, "Alice", 90)

    assert manager.search_student("Rahul") == []


def test_search_empty_name():
    manager = StudentManager()

    with pytest.raises(ValueError):
        manager.search_student("")
