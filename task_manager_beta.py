import sqlite3
import textwrap
from datetime import datetime as date_time, timedelta as time_delta

path = "D:\\DP STUFF\\COMPUTER SCIENCE\\Task manager database.db"
cTimeSep = " "
cTimeSpec = "minutes"
cDaysInWeek = 7
cStatus = ["New", "Ongoing", "Complete"]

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
    def GetStatus(self):
        return self.__status
    
    def DisplayDuration(self):
        return str(self.__duration)

    def DisplayPriority(self):
        if (self.__priority is None) or (self.__priority == False) or (self.__priority == "No"):
            return "No"
        else:
            return "Yes"
    
    def GetStartTime(self):
        if self.__start_time is None:
            return ""
        else:
            return self.__start_time
    def GetPriority(self):
        return self.__priority
    
    def DisplayStatus(self):
        return cStatus[self.__status-1]

    def SetPriority(self, priority):
        self.__priority = (priority == True) or (priority == "Yes")

    def SetName(self, name):
        self.__name = name

    def SetDescription(self, description):
        self.__description = description

    def SetDuration(self, duration):
        self.__duration = duration

    def SetStartTime(self, start_time):
        self.__start_time = start_time

    def SetStatus(self, status):
        self.__status = cStatus.index(status) +1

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
 
def CalculateStartAndEndWeekDate(AnyDate: date_time):
    WeekStartDate = AnyDate.replace(hour=0, minute=0, microsecond= 0, second =0) - time_delta(days = AnyDate.weekday())
    WeekEndDate = WeekStartDate + time_delta(days = cDaysInWeek)

    return ([WeekStartDate,WeekEndDate])

def add_task(DBconnection, DBcursor, name, description, duration, start_time, priority, status):
    DBcursor.execute("INSERT INTO Tasks (Name, Description, Duration, StartTime, Priority, StatusID) VALUES (?,?,?,?,?,?)", (name, description, duration, start_time, priority, status))
    DBconnection.commit()
    print(f"Task, '{name}', added successfully.")

def remove_task(DBconnection, DBcursor):
    Task_ID = input("Enter task ID: ")
    DBcursor.execute("SELECT TaskID FROM tasks WHERE TaskID = " + Task_ID + ";")
    if DBcursor.fetchone() is None:
        print(f"Task does not exist :(") 
    else:
        DBcursor.execute("DELETE FROM tasks WHERE TaskID = " + Task_ID + ";")
        DBconnection.commit()
        print(f"Task deleted.") 

def edit_task(DBconnection, DBcursor):
    Task_ID = input("Enter task ID: ")
    DBcursor.execute("SELECT * FROM Tasks WHERE TaskID = " + Task_ID + ";")
    row = DBcursor.fetchone()
    if row is None:
        print(f"Task does not exist :(")
    else:
        Original = Task(*row)
        Edited = Original
        temp = input("Name ("+ Edited.GetName() +"): ")
        if temp != "":
            Edited.SetName(temp)
        temp = input("Description ("+ Edited.GetDescription() +"): ")
        if temp != "":
            Edited.SetDescription(temp)
        temp = input("Duration ("+ Edited.DisplayDuration() +"): ")
        if temp != "":
            Edited.SetDuration(temp)
        temp = input("Start time ("+ Edited.GetStartTime() +"): ")
        if temp != "":
            Edited.SetStartTime(temp)
        temp = input("Priority ("+ Edited.DisplayPriority() +"): ")
        if temp != "":
            Edited.SetPriority(temp)
        temp = input("Status ("+ Edited.DisplayStatus() +"): ")
        if temp != "":
            Edited.SetStatus(temp) 
        DBcursor.execute("UPDATE Tasks SET Name = ?, Description = ?, Duration = ?, StartTime = ?, Priority = ?, StatusID = ? WHERE TaskID = ? ;", 
                         (Edited.GetName(), Edited.GetDescription(), Edited.GetDuration(), Edited.GetStartTime(), Edited.GetPriority(), Edited.GetStatus(), Task_ID))
        DBconnection.commit()        
 

        
def get_tasks_list_fromDB(DBcursor,StartDate:date_time, EndDate:date_time):
    
    TasksList = []
    
    query = "SELECT TaskID, Name, Description, Duration, StartTime, Priority, Status FROM Tasks INNER JOIN Status ON TASKs.StatusID = Status.ID"

    if (not StartDate is None) and (not EndDate is None):
        query +=  " WHERE StartTime >= '" + StartDate.isoformat(cTimeSep)+"' AND StartTime < '"+ EndDate.isoformat(cTimeSep) + "';"
    elif (not StartDate is None):
        query +=  " WHERE StartTime >= '" + StartDate.isoformat(cTimeSep)+"';"
    elif (not EndDate is None):
        query +=  " WHERE StartTime < '"+ EndDate.isoformat(cTimeSep) + "';"
    else:
        query += ";"
    DBcursor.execute(query)
    
    # Fetch all rows and put into list of class Task
    for row in DBcursor:
        TasksList.append(Task(*row))

    return TasksList

def display_tasks_list(ListOfTasks):
    myTask: Task

    for myTask in ListOfTasks:
        myTask.DisplayToConsole()

    for myTask in ListOfTasks:
        myTask.DisplayAsRow()


def display_current_week(DBcursor):
    week_dates = CalculateStartAndEndWeekDate(date_time.now())
    weeklyTasks = get_tasks_list_fromDB(DBcursor, week_dates[0], week_dates[1])
    display_tasks_list(weeklyTasks)

def display_previous_week(DBcursor):
    week_dates = CalculateStartAndEndWeekDate(date_time.now()-time_delta(days=cDaysInWeek))
    weeklyTasks = get_tasks_list_fromDB(DBcursor, week_dates[0], week_dates[1])
    display_tasks_list(weeklyTasks)

def display_next_week(DBcursor):
    week_dates = CalculateStartAndEndWeekDate(date_time.now()+time_delta(days=cDaysInWeek))
    weeklyTasks = get_tasks_list_fromDB(DBcursor, week_dates[0], week_dates[1])
    display_tasks_list(weeklyTasks)

def display_all_tasks(DBcursor):
    weeklyTasks = get_tasks_list_fromDB(DBcursor, None, None)
    display_tasks_list(weeklyTasks)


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


def Task_manager(DBconnection, DBcursor):
    while True:
        print("Task manager main menu")
        print("To add a task, press 1")
        print("To delete a task, press 2")
        print("To edit a task, press 3")
        print('To display all tasks, press 4')
        print("To display the current week tasks, press 5")
        print("To display the previous week tasks, press 6")
        print("To display the next week tasks, press 7")
        print("To exit, press 0")
        choice = input("select option:") 
        if choice == "1":
            name = input("Enter the task name: ")
            description = input("Enter task description: ")
            duration = input("Enter the task duration (min): ")
            start_time = input("Enter start time: ")
            priority = input("Is priority? [Y/N]: ")
            status = input("Set status [New, Ongoingoing, Complete]: ")
            add_task(DBconnection, DBcursor, name, description, duration, start_time, priority, status)

        elif choice == "2":
            remove_task(DBconnection, DBcursor)

        elif choice == "3":
            edit_task(DBconnection, DBcursor)

        elif choice == "4":
           display_all_tasks(DBcursor)

        elif choice == "5":
            display_current_week(DBcursor)

        elif choice == "6":
            display_previous_week(DBcursor)

        elif choice == "7":
            display_next_week(DBcursor)

        elif choice == "0":
            print("Exiting task manager")
            break
        else: 
            print("Invalid command")


try:
   
    # Connect to SQLite Database and create a cursor
    sqliteConnection = sqlite3.connect(path)
    SQLcursor = sqliteConnection.cursor()

    myTasks = []
    
    Task_manager(sqliteConnection, SQLcursor)

    # Close the cursor after use
    SQLcursor.close()
    # Commit changes to DB
    sqliteConnection.commit()

except sqlite3.Error as error:
    print('DB error occurred -', error)

finally:
    # Ensure the database connection is closed
    if sqliteConnection:
        sqliteConnection.close()
       # print('SQLite Connection closed')


