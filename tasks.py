class Task:
    
    list_of_tasks = []  # noqa: RUF012
    
    def __init__(self, description, time, status=False):
        self.description = description
        self.time = time
        self.status = status
        Task.list_of_tasks.append(self)

    def task_done(self):
        self.status = True
        return self.status

def add_task(description, time):
    return Task(description, time)

def show_task_list():
    has_tasks = False
    for task in Task.list_of_tasks:
        if not task.status:
            print(f"Task: {task.description}, Time: {task.time}, Status: {'Not Done'}")
            has_tasks = True
    if not has_tasks:
        print("No tasks to display.")

task1 = Task("Finish homework", "2 hours")
task2 = Task("Clean the house", "1 hour")
task3 = Task("Go grocery shopping", "30 minutes")
task4 = add_task("Read a book", "1 hour")
task5 = add_task("Exercise", "45 minutes")
task1.task_done()
task5.task_done()

show_task_list()

