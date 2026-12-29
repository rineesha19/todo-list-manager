def complete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, start=1):
        print(i, task["task"])

    number = int(input("Enter task number to complete: "))

    if 1 <= number <= len(tasks):
        tasks[number - 1]["completed"] = True
        print("Task completed successfully!")
    else:
        print("Invalid task number.")
