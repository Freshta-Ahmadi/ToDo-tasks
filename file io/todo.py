import pretty_tables
# from pretty_tables import
todo = {}


def loud_data():
    with open("task_todo.txt", "r") as f:
        for line in f.readlines():
            task = line.strip().split(":")
            todo[task[0]] = task[1]


def add_task(task, mark):
    if task in todo:
        print("Task already exists")
    else:
        todo[task] = mark
    return


def remove_task(task):
    if task in todo:
        todo.pop(task)
        print(f"Task {task} removed")
    else:
        print(f"Task {task} not found")


def edit_mark(task, remark):
    if task in todo:
        todo[task] = remark
        print(f"{task} has been edited")
    else:
        print(f"{task} not found")


def edit_task(old_task, new_task):
    for task, mark in todo.items():
        if task == old_task:
            todo.pop(old_task)
            todo[new_task] = mark
    else:
        print(f"{old_task} does not exist")


def show_tasks(task):
    if task in todo:
        head = ["Task", "Mark"]
        row = [[task, todo[task]]]
        colors = [Color.red, Color.yellow]
        table = pretty_tables.create(heads= head, rows=row, colors=colors)
        print(table)
    else:
        print(f"{task} not found")


def show_all_tasks():
    head = ["Task", "Mark"]
    row = []
    for task, mark in todo.items():
        row.append([task, mark])
    colors = [Color.red, Color.yellow]
    table = pretty_table.create(heads=head, rows=row, colors=colors)
    print(table)


def save():
    with open("task_todo.txt", "w") as file:
        new_task = ""
        for task, mark in todo.items():
            new_task += f"{task}:{mark}\n"
        file.write(new_task)


def main():
    loud_data()
    while True:
        print("""1.To show all tasks. \n2. To show task by name.\n3. To add task \n4. To edit task \n5. To edit marks \n6. to delete task\n7. to exit""")
        choice = int(input(""))
        if choice == 1:
            show_all_tasks()
        elif choice == 2:
            task_name = input("enter task name: ")
            show_tasks(task_name)
        elif choice == 3:
            added_task = input("enter your task: ")
            added_mark = input("enter your mark: ")
            add_task(added_task, added_mark)
        elif choice == 4:
            old_task = input("enter your old task: ")
            new_task = input("enter a new task: ")
            edit_task(old_task, new_task)
        elif choice == 5:
            chosen_task = input("enter your task: ")
            chosen_remark = input("enter a new mark: ")
            edit_mark(chosen_task, chosen_remark)
        elif choice == 6:
            task = input("enter your task: ")
            remove_task(task)
        elif choice == 7:
            print("Thank you")
            break
    save()


if __name__ == "__main__":
    main()

