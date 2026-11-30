import sqlite3
import textwrap

path = "D:\\DP STUFF\\COMPUTER SCIENCE\\Task manager database.db"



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
            name = input("Enter the task name: ")
            description = input("Enter task description: ")
            duration = input("Enter the task duration (min): ")1
            start_time = input("Enter start time: ")
            priority = input("Is priority? [Y/N]: ")
            status = input("Set status [New, Ongoingoing, Complete]: ")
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


        

class Task:
    def __init__(self, ID, name, description, duration, start_time, priority, status):
        self.__ID = ID
        self.__name = name
        self.__description = description
        self.__duration = duration
        self.__start_time = start_time
        self.__priority = priority
        self.__status = status
    def GetID(self):
        return self.__ID
    def GetName(self):
        return self.__name
    def GetDescription(self):
        return self.__description
    def GetDuration(self):
        return self.__duration
    def GetStartTime(self):
        if self.__start_time is None:
            return ""
        else:
            return self.__start_time
    def GetPriority(self):
        return self.__priority
    def GetStatus(self):
        return self.__status

    def SetPriority(self, priority):
        self.__priority = priority
#    def SetStatus(self):
        #
    def DisplayToConsole(self):
        print("[", self.GetID(), "]", self.GetName(),"- HighPrio" if self.GetPriority() else "")
        print(self.GetStartTime(), "(", self.GetDuration(), " min), status:", self.GetStatus())
        print(self.GetDescription())
       # print("\n")

    def DisplayAsRow(self):
        print("|!" if self.GetPriority() else "| ",f"{self.GetID():>5d}|",textwrap.shorten(self.GetName(),width=20,placeholder="...").ljust(20," "),end="")
        print("|",self.GetStartTime().rjust(16," "),f"({self.GetDuration():>4d} min) |",self.GetStatus().ljust(10," "),"|")
      #  print("|",textwrap.shorten(self.GetDescription(),width=50,placeholder="...").ljust(70," "),"|")
        print("".center(74,"-"))
 


try:
    Task_manager()
    # Connect to SQLite Database and create a cursor
    sqliteConnection = sqlite3.connect(path)
    cursor = sqliteConnection.cursor()

    query = "SELECT TaskID, Name, Description, Duration, StartTime, Priority, Status FROM Tasks INNER JOIN Status ON TASKs.StatusID = Status.ID;"
    cursor.execute(query)

    myTasks = []

    # Fetch all rows and put into list of class Task
    for row in cursor:
        myTasks.append(Task(*row))



    for myTask in myTasks:
        myTask.DisplayToConsole()

    for myTask in myTasks:
        myTask.DisplayAsRow()

    
    insert_query = "INSERT INTO Tasks (Name, Description, Duration, Priority, StatusID) VALUES (?,?,?,?,?)"
    #cursor.execute(insert_query, ("Nowe zadanie", "Napisz program", 250, False, 2))
    
    # Close the cursor after use
    cursor.close()
    # Commit changes to DB
    sqliteConnection.commit()

except sqlite3.Error as error:
    print('DB error occurred -', error)

finally:
    # Ensure the database connection is closed
    if sqliteConnection:
        sqliteConnection.close()
       # print('SQLite Connection closed')
