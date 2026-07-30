from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).parent


def load_data(filename):
    path = BASE_DIR / filename
    return pd.read_csv(path)


def inspect_data(df):
    print(df.head())
    print(df.shape)
    print(df.dtypes)
    print(df.isnull())
    """
    打印数据基本信息

    需要完成：

    查看前5行

    查看数据规模

    查看数据类型

    查看缺失值

    """


def analyze_data(df):
    total_employees = len(df)
    print("员工总人数:")
    print(total_employees)

    average_salary = df["salary"].mean()
    print("\n平均工资:")
    print(average_salary)

    max_salary = df["salary"].max()
    print("\n最高工资:")
    print(max_salary)

    min_salary = df["salary"].min()
    print("\n最低工资:")
    print(min_salary)

    it_employees = df[df["department"] == "IT"]
    print("\nIT部门员工:")
    print(it_employees)

    high_salary = df[df["salary"] > 10000]
    print("\n工资大于10000的员工:")
    print(high_salary)

    sorted_salary = df.sort_values(by="salary", ascending=False)
    print("\n工资排序:")
    print(sorted_salary)

    department_count = df["department"].value_counts()
    print("\n部门人数:")
    print(department_count)

    department_salary = df.groupby("department")["salary"].mean()
    print("\n部门平均工资:")
    print(department_salary)

    city_salary = df.groupby("city")["salary"].mean()
    print("\n城市平均工资:")
    print(city_salary)

    max_salary_employee = df.loc[df["salary"].idxmax()]
    print("\n最高工资员工:")
    print(max_salary_employee)

    df["join_date"] = pd.to_datetime(df["join_date"])
    new_employees = df[df["join_date"].dt.year >= 2022]
    print("\n2022年以后入职员工:")
    print(new_employees)
    """
    完成下面分析：

    1. 员工总人数

    2. 平均工资

    3. 最高工资

    4. 最低工资

    5. IT部门员工

    6. 工资大于10000的员工

    7. 按工资降序排序

    8. 每个部门人数

    9. 每个部门平均工资

    10. 每个城市平均工资

    """


def main():

    df = load_data("employees.csv")

    inspect_data(df)

    analyze_data(df)


if __name__ == "__main__":
    main()
