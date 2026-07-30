fpath = "/Users/zhangpenghao/Downloads/employees_scores.txt"


def parse_data(line):
    data = line.strip().split(",")
    return {
        "id": data[0],
        "name": data[1],
        "department": data[2],
        "Python": int(data[3]),
        "SQL": int(data[4]),
        "AI": int(data[5]),
    }


def read_file(path):
    employees = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            employees.append(parse_data(line))
    return employees


def get_employee_scores(employee):
    return [
        employee["Python"],
        employee["SQL"],
        employee["AI"],
    ]


def calculate_average(nums):
    return sum(nums) / len(nums)


def calculate_employee_average(employees):
    result = {}

    for employee in employees:
        result[employee["name"]] = calculate_average(get_employee_scores(employee))

    return result


def calculate_subject_average(employees):
    totals = {
        "Python": [],
        "SQL": [],
        "AI": [],
    }

    for employee in employees:
        totals["Python"].append(employee["Python"])
        totals["SQL"].append(employee["SQL"])
        totals["AI"].append(employee["AI"])

    return {subject: calculate_average(scores) for subject, scores in totals.items()}


def calculate_department_average(employees):
    department_total = {}
    department_count = {}

    for employee in employees:
        department = employee["department"]
        avg = calculate_average(get_employee_scores(employee))

        department_total[department] = department_total.get(department, 0) + avg

        department_count[department] = department_count.get(department, 0) + 1

    return {
        department: department_total[department] / department_count[department]
        for department in department_total
    }


def find_top_employee(employees):

    top_name = ""
    top_score = -1

    for employee in employees:
        total = sum(get_employee_scores(employee))

        if total > top_score:
            top_score = total
            top_name = employee["name"]

    return top_name


def main():

    employees = read_file(fpath)

    return {
        "employee_average": calculate_employee_average(employees),
        "department_average": calculate_department_average(employees),
        "top_employee": find_top_employee(employees),
        "subject_average": calculate_subject_average(employees),
    }


print(main())
