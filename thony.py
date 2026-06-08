todo = {'salary': 'done', 'go school': 'done','homework': 'not done'}
def edit_mark(task, remark):
    if task in todo:
        print(f"Task {task} edited")
        todo[task]: remark
    else:
        print(f"Task {task} not found")
# loud_data()
edit_mark("go school", "not done")
print(todo)