def add_task(tasks):
    task = input("Enter a task: ")

    tasks.append({
        "task": task,
        "completed": False
    })

    print("Task added successfully!")
