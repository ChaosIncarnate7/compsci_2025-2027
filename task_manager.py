import sqlite3

path = "D:\\DP STUFF\\COMPUTER SCIENCE\\Task manager database.db"

class Task:
    def __init__(self, name, description, duration, start_time, priority, status):
        self.__name = name
        self.__description = description
        self.__duration = duration
        self.__start_time = start_time
        self.__priority = priority
        self.__status = status
    def GetName(self):
        return self.__name
    def GetDescription(self):
        return self.__description
    def GetDuration(self):
        return self.__duration
    def GetStartTime(self):
        return self.__start_time
    def SetPriority(self, priority):
        priority == bool
    def SetStatus(self):
        #
    def DisplayToConsole(self, name, description, duration, start_time, priority, status):
        print(self.GetName, self.GetDescription, self.GetDuration, self.GetStartTime, self.SetPriority, self.SetStatus)

try:
    # Connect to SQLite Database and create a cursor
    sqliteConnection = sqlite3.connect(path)
    cursor = sqliteConnection.cursor()
    print('DB Init')

    # Execute a query to get the SQLite version
    query = 'SELECT sqlite_version();'
    cursor.execute(query)

    # Fetch and print the result
    result = cursor.fetchall()
    print('SQLite Version is {}'.format(result[0][0]))

    query = "SELECT TaskID, Name, Description, Duration, StartTime, Priority, Status FROM Tasks INNER JOIN Status ON TASKs.StatusID = Status.ID;"
    cursor.execute(query)
    result = cursor.fetchall()

    for i in range(len(result)):
        for j in range(len(result[i])):
            print("|",result[i][j], end='')
        print("|")

    # Close the cursor after use
    cursor.close()

except sqlite3.Error as error:
    print('Error occurred -', error)

finally:
    # Ensure the database connection is closed
    if sqliteConnection:
        sqliteConnection.close()
        print('SQLite Connection closed')




# main menu attempt:

task_manager = []

def add_task(name, description, duration, start_time, priority, status):
    task_manager.append([name, description, duration, start_time, priority, status])
    print(f"Added {name} to tasks")
    return None

def remove_task():
    if len(task_manager) == 0:
        print("There are no tasks to delete")
    else:
        task_manager.pop(-1) 
        print("The task has been deleted")
    return None

def show_task_manager():
    print("Current tasks:")
    for Task in task_manager:
        print(Task)
    return None

def change_priority():
    if set_priority == False:
        set_priority = True
    elif set_priority == True:
        set_priority = False
    return None

def change_status():
    choice = input("What is the new status of the task?")
    if choice == "1":
        status = "new"
    elif choice == "2":
        status = "ongoing"
    elif choice == "3":
        status - "complete"
    else:
        print("invalid status input")


def Task_manager():
    while True:
        print("Task manager main menu")
        print("To add a task, press 1")
        print("To delete a task, press 2")
        print("To change a task's priority, press 3")
        print("To change a task's status, press 4")
        print('To display all tasks, press 5')
        print("To exit, press 0")
        choice = input("select option:")
        if choice == "1":
            name = input("Enter the task name")
            description = input("Enter task description")
            duration = input("Enter the task duration")
            start_time = input("Enter start time")
            priority = input("Is priority?")
            status = input("Set status")
            add_task(name, description, duration, start_time, priority, status)
        elif choice == "2":
            remove_task()
        elif choice == "3":
            change_priority()
        elif choice == "4":
            change_status()
        elif choice == "5":
           show_task_manager()
        elif choice == "0":
            print("Exiting task manager")
            break
        else: 
            print("Invalid command")

Task_manager()


        