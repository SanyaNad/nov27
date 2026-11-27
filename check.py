from main import get_robot_status, can_start_mission

def check_status(battery, expected_status):
    actual_status = get_robot_status(battery)
    assert actual_status == expected_status
    print(f"Check completed: battery: {battery}% = {actual_status}")

try:
    get_robot_status(-1)
    assert False
except ValueError:
    print("Check passed: negative battery charge called an error.")

check_status(100, "Ready for mission.")
check_status(21, "Ready for mission.")

check_status(20, "Charge needed.")
check_status(0, "Charge needed.")

try:
    get_robot_status(-1)
    assert False
except ValueError:
    print("Check passed: negative battery charge called an error.")

def check_mission(battery, task_en, expected_result):
    actual_result = can_start_mission(battery, task_en)
    assert actual_result == expected_result
    print(f"Check completed: battery: {battery}%, task energy: {task_en}% => {actual_result}")

check_mission(80, 30, True)
check_mission(21, 20, True)

check_mission(20, 10, False)
check_mission(50, 70, False)
check_mission(0, 1, False)