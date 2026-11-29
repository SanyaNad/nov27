def get_robot_status(battery):
    if battery < 0 or battery > 100:
        raise ValueError("Battery charge must be between 0 and 100.")
    if battery <= 20:
        return "Charge needed."
    return "Ready for mission."

'''
battery = int(input("Enter battery charge: "))
print(get_robot_status(battery))
'''

def can_start_mission(battery, task_en):
    if battery < 0 or battery > 100:
        raise ValueError("Battery charge must be between 0 and 100.")
    if task_en <= 0 or task_en > 100:
        raise ValueError("Task energy must be between 1 and 100.")
    if battery <= 20 or task_en > battery:
        return False
    return True