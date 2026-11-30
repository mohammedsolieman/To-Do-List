import os

def add_task():
        while True:
                task = input("enter the task: ")
                if not task:
                        print("task can not be empty")
                else:
                        task_info = {"task": task, "completed": False}
                        tasks.append(task_info)
                        print("task added to the list successfully")
                        break

def mark_task():

        incomplete_tasks = []
        for task in tasks:
                if task["completed"] == False:
                        incomplete_tasks.append(task)


        if not incomplete_tasks:
                print(" no tasks to mark as complete")
                return

        print("tasks:")
        for i, task in enumerate(incomplete_tasks):
                print(f"{i+1}.{task}")
        while True:
                try:
                        choice = int(input("enter task number: "))
                        if choice < 1 or choice >len(incomplete_tasks):
                                print("The task number is not true")
                        else:
                                break
                except ValueError:
                        print("please enter task number")
                except IndexError:
                        print("The task number is not true")

        incomplete_tasks[choice -1]["completed"]= True
        print("task marked completed successfully")


#Avoid displaying percentage in delete_task functions


def view_tasks():
        if not tasks:
                print("there is no any task")
                return
        print("tasks:")
        for i, task in enumerate(tasks):
                print(f"{i+1}.{task}")


        #Calculate the number of completed tasks

        tasks_num = 0
        complete_tasks_num = 0
        for task in tasks:
                tasks_num = tasks_num + 1
                if task["completed"] == True:
                        complete_tasks_num = complete_tasks_num + 1
#calculate the number of all tasks                
# Calculate the percentage of completed tasks
        percentage = complete_tasks_num / tasks_num  *100 
        print("%", percentage, "completed")
        print("_"*20)        


def delete_task():
        view_tasks()
        if not tasks:
                return
        while True:
                try:
                        task_number = int(input("enter task number: "))
                        if task_number < 1 or task_number >len(tasks):
                                print("the task number is not true")
                        else:
                                removed_task = tasks.pop(task_number - 1)
                                print(f"task: {removed_task} removed succeesfully")
                                break
                except ValueError:
                        print("please enter task number")







tasks =[]
print("========== TO DO LIST ==========")
menu = """1. Add Task
2. View Tasks
3. Mark Task as Complete
4. Delete Task
5. exit"""
while True:
        print(menu)
        choice = input("enter you choice: ")
        if choice =="1":
                add_task()
        elif choice =="2":
                view_tasks()
        elif choice =="3":
                mark_task()
        elif choice =="4":
                delete_task()
        elif choice =="5":
                break
        else:
                print("please enter a number between 1 and 5")