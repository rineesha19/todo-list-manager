def delete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, start=1):
        print(i, task["task"])

    number = int(input("Enter task number to delete: "))

    if 1 <= number <= len(tasks):
        tasks.pop(number - 1)
        print("Task deleted successfully!")
    else:
        print("Invalid task number.")
