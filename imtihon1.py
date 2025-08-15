def assign_employee_ids(employee_ids: list, prefix: str) -> list:
    lst = []
    for i in employee_ids:
     natija = prefix + str(i)
     lst.append(natija)
    return lst

employee_ids = [101, 102, 103, 104]
prefix = "EMP"
print(assign_employee_ids(employee_ids,prefix))
