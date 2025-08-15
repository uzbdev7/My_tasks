def count_passing_students(grades: list[int], passingGrade: int) -> int:
 lst = [i for i in grades if i >= passingGrade]
 return len(lst)
grades = [45, 60, 75, 30, 90,69]
passingGrade = 60
print(count_passing_students(grades,passingGrade))
