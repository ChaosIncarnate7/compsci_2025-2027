import sqlite3
import textwrap
from datetime import datetime as date_time, timedelta as time_delta

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

#path = "D:\\DP STUFF\\COMPUTER SCIENCE\\Task manager database.db"
path = "Task manager database.db"

cTimeSep = " "
cTimeSpec = "minutes"
cDaysInWeek = 7
cAbortEntry = "ABORT"
cYesSet = {"YES", "Y"}
cNoSet = {"NO", "N"}
cWeekDays = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
FONTSfolder = "C:/Windows/Fonts/"
constNotScheduled = "Unscheduled"

class Task:
    def __init__(self, ID = 0, name = "", description = "", duration = 0, start_time = None, priority = False, status = ""):
        self.__ID: int = ID
        self.__name: str = name
        self.__description: str = description
        self.__duration: int = duration
        self.SetStartTime(start_time)
        self.SetPriority(priority)
        self.__status:str = status

    def UpdateTask(self, name = "", description = "", duration = 0, start_time = None, priority = False, status = ""):
        self.SetName(name)
        self.SetDescription(description)
        self.SetDuration(duration)
        self.SetStartTime(start_time)
        self.SetPriority(priority)
        self.SetStatus(status)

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
        return self.__start_time
    
    def IsScheduled(self):
        return not self.__start_time is None
    
    def GetStartTimeOnlyAsStr(self) -> str:
        if self.__start_time is None:
            return ""
        else:
            return self.__start_time.time().isoformat(cTimeSpec)

    def GetStartDateTimeAsStr(self) -> str:
        if self.__start_time is None:
            return ""
        else:
            return self.__start_time.isoformat(cTimeSep, cTimeSpec)
        
    def GetStartTimeToDB(self) -> str:
        if self.__start_time is None:
            return None
        else:
            return self.__start_time.isoformat(cTimeSep, cTimeSpec)
        
    def GetPriority(self):
        return self.__priority
    
    def GetPriorityToDB(self):
        return 1 if self.__priority == True else 0
    
    def SetPriority(self, priority):
        self.__priority = (priority == True) or (isinstance(priority,int) and (priority >= 1)) or (isinstance(priority,str) and (priority.upper() in cYesSet))
        
    def SetName(self, name):
        self.__name = name

    def SetDescription(self, description):
        self.__description = description

    def SetDuration(self, duration):
        self.__duration = duration

    def SetStartTime(self, start_time:date_time=None):
        self.__start_time = date_time.fromisoformat(start_time) if isinstance(start_time, str) else start_time

    def SetStatus(self, status):
        self.__status = status

    def DisplayToConsole(self):
        print("Task details:")
        print("ID: ", self.GetID(),"- HighPrio" if self.GetPriority() else "", ", status:", self.GetStatus())
        print("Name: ", self.GetName())
        print("Description: ",self.GetDescription())
        print("Start: ",self.GetStartDateTimeAsStr(), "duration: ", self.GetDuration(), "min")
        print("")

    def DisplayAsRow(self, ShowStartDate:bool = True):
        print("|!" if self.GetPriority() else "| ",f"{self.GetID():>3d} |",textwrap.shorten(self.GetName(),width=20,placeholder="...").ljust(20," "),end="")
        if ShowStartDate: 
            print("|",self.GetStartDateTimeAsStr().rjust(16," "),end=" ")
        else:
            print("|",self.GetStartTimeOnlyAsStr().center(9," "),end="")
        print("|"f"{self.GetDuration():>5d} min |",self.GetStatus().ljust(10," "),end="")
        print("|",textwrap.shorten(self.GetDescription(),width=50,placeholder="...").ljust(50," "),"|")
        print("".center(125 if ShowStartDate else 117,"-"))

class DBhandler:
    def __init__(self, SQLitePath:str=None):
        self.__ConnectedToDB: bool = False
        self.__PathToSQLite: str = SQLitePath
        self.__SQLiteConnection: sqlite3.Connection = None
        self.__dictStatus = {} 

    def __del__(self):
        if not self.__SQLiteConnection is None:
            self.__SQLiteConnection.close()

    def IsConnectedToDB(self) -> bool:
        return self.__ConnectedToDB

    def ConnectAndCheckDB(self)-> bool:
        try:
            if (self.__PathToSQLite != None) and (self.__PathToSQLite != ""):
                self.__SQLiteConnection = sqlite3.connect(self.__PathToSQLite)

                #Run test query to check DB structure
                cursor = self.__SQLiteConnection.cursor()
                query = "SELECT TaskID, Name, Description, Duration, StartTime, Priority, ID, Status FROM Tasks INNER JOIN Status ON TASKs.StatusID = Status.ID LIMIT 1;"
                cursor.execute(query)

                #Read STATUS table to dictionary
                query = "SELECT Status, ID FROM Status ORDER BY ID;"
                cursor.execute(query)
                for row in cursor:
                    self.__dictStatus[str(row[0])]=int(row[1])
        except:
            #If DB error clear connection
            del self.__SQLiteConnection
            self.__SQLiteConnection = None
        finally:
            #Set connected to DB status to True if Connection exist
            self.__ConnectedToDB = self.__SQLiteConnection != None
            return self.IsConnectedToDB()
    
    def GetStatusDictionary(self):
        return self.__dictStatus
    
    def AddTaskToDB(self, NewTask: Task = None):
        try:
            result = False
            errText = ""

            if NewTask is None:
                errText =  "No task to add!"
            elif self.IsConnectedToDB() == False:
                errText  = "No active connection to DB!"
            else:
                cursor = self.__SQLiteConnection.cursor()
                query = "INSERT INTO Tasks (Name, Description, Duration, StartTime, Priority, StatusID) VALUES (?,?,?,?,?,?);"
                cursor.execute(query,(NewTask.GetName(), NewTask.GetDescription(), NewTask.GetDuration(), NewTask.GetStartTimeToDB(), NewTask.GetPriorityToDB(), self.__dictStatus[NewTask.GetStatus()],))
                self.__SQLiteConnection.commit()
                result = True

        except Exception as exc:
            errText = str(exc)
        finally:
            return (result, errText)

    def RemoveTaskFromDB(self, TaskID : int = 0):
        try:
            result = False
            errText = ""

            if TaskID <= 0:
                errText =  "Wrong Task ID: " + str(TaskID) + "!"
            elif self.IsConnectedToDB() == False:
                errText  = "No active connection to DB!"
            else:
                cursor = self.__SQLiteConnection.cursor()
                query = "SELECT TaskID FROM Tasks WHERE TaskID = ?;"
                cursor.execute(query, (TaskID,))
                if cursor.fetchone() is None:
                    errText = "Task doesn't exist in DB!"
                else:
                    query = "DELETE FROM Tasks WHERE TaskID = ?;"
                    cursor.execute(query, (TaskID,))
                    self.__SQLiteConnection.commit()
                    result = True

        except Exception as exc:
            errText = str(exc)
        finally:
            return (result, errText)        

    def UpdateTaskInDB(self, EditedTask: Task = None):
        try:
            result = False
            errText = ""

            if EditedTask is None:
                errText =  "No task to edit!"
            elif self.IsConnectedToDB() == False:
                errText  = "No active connection to DB!"
            else:
                cursor = self.__SQLiteConnection.cursor()
                query = "SELECT TaskID FROM Tasks WHERE TaskID = ?;"
                cursor.execute(query, (EditedTask.GetID(),))
                if cursor.fetchone() is None:
                    errText = "Task doesn't exist in DB!"
                else:
                    query = "UPDATE Tasks SET Name = ?, Description = ?, Duration = ?, StartTime = ?, Priority = ?, StatusID = ? WHERE TaskID = ? ;"
                    cursor.execute(query, (EditedTask.GetName(), EditedTask.GetDescription(), EditedTask.GetDuration(), EditedTask.GetStartTimeToDB(), EditedTask.GetPriorityToDB(), self.__dictStatus[EditedTask.GetStatus()], EditedTask.GetID(),))
                    self.__SQLiteConnection.commit()
                    result = True

        except Exception as exc:
            errText = str(exc)
        finally:
            return (result, errText)

    def GetTaskFromDB(self, ExistingTask:Task):
        try:
            result = False
            errText = ""

            if self.IsConnectedToDB() == False:
                errText  = "No active connection to DB!"
            else:
                query = "SELECT Name, Description, Duration, StartTime, Priority, Status FROM Tasks INNER JOIN Status ON TASKs.StatusID = Status.ID WHERE TaskID=?;"
               
                cursor = self.__SQLiteConnection.cursor()
                cursor.execute(query, (ExistingTask.GetID(),))
                row = cursor.fetchone()
                if row is None:
                    errText = "TaskID: "+ str(ExistingTask.GetID()) + " doesn't exist in DB!"
                else:
                    ExistingTask.UpdateTask(*row)
                    result = True

        except Exception as exc:
            errText = str(exc)
        finally:
            return (result, errText)  

    def GetTasksFromDB(self, TasksList:Task=[], StartDate:date_time = None,  EndDate: date_time = None):
        try:
            result = False
            errText = ""
            TasksList.clear()

            if self.IsConnectedToDB() == False:
                errText  = "No active connection to DB!"
            else:
                query = "SELECT TaskID, Name, Description, Duration, StartTime, Priority, Status FROM Tasks INNER JOIN Status ON TASKs.StatusID = Status.ID"
                if (not StartDate is None) and (not EndDate is None):
                    query +=  " WHERE StartTime >= '" + StartDate.isoformat(cTimeSep,cTimeSpec)+"' AND StartTime < '"+ EndDate.isoformat(cTimeSep, cTimeSpec) + "'"
                elif (not StartDate is None):
                    query +=  " WHERE StartTime >= '" + StartDate.isoformat(cTimeSep, cTimeSpec)+"'"
                elif (not EndDate is None):
                    query +=  " WHERE StartTime < '"+ EndDate.isoformat(cTimeSep, cTimeSpec) + "'"
                
                query += " ORDER BY StartTime;"
                
                cursor = self.__SQLiteConnection.cursor()
                cursor.execute(query)
                # Fetch all rows and put into list of class Task
                for row in cursor:
                    TasksList.append(Task(*row))
                result = True

        except Exception as exc:
            errText = str(exc)
        finally:
            return (result, errText)   

def CalculateStartAndEndWeekDate(AnyDate: date_time):
    WeekStartDate = AnyDate.replace(hour=0, minute=0, microsecond= 0, second =0) - time_delta(days = AnyDate.weekday())
    WeekEndDate = WeekStartDate + time_delta(days = cDaysInWeek)

    return ([WeekStartDate,WeekEndDate])

def QueryForTaskDetails(NewOrEditedTask: Task, dictStatus = {}) -> bool:
    result = False
    abort = NewOrEditedTask is None

    if not abort:
        newtask = NewOrEditedTask.GetID() == 0 #new task has ID=0

    if newtask:
        print("Enter data for new task, to abort this operation type:", cAbortEntry)
    else:
        print("You are editing existing task, to leave field unchanged just press ENTER, to abort this operation type:", cAbortEntry)
        NewOrEditedTask.DisplayToConsole()
        
    while not abort:
        input_name = input("Name: ")
        abort = input_name == cAbortEntry
        if abort: break
        if input_name == "": 
            if newtask:
                print("Name can not be empty!")
            else:
                input_name = NewOrEditedTask.GetName()
                break
        else:
            break

    while not abort:
        input_description = input("Description: ")
        abort = input_description == cAbortEntry
        if abort: break
        if input_description == "":
            if newtask:
                print("Description can not be empty!")
            else:
                input_description = NewOrEditedTask.GetDescription()
                break                
        else:
            break

    while not abort:
        try:
            input_duration = input("Duration [min]: ")
            abort = input_duration == cAbortEntry
            if abort: break
            if (input_duration == "") and (not newtask):
                input_duration = NewOrEditedTask.GetDuration()
            else:
                input_duration = int(input_duration)
            break
        except:
            print("Duration must be an Integer value!")

    while not abort:
        input_start_time = input("Start date-time [YYYY-MM-DD HH:DD]: ")
        abort = input_start_time == cAbortEntry
        if abort: break
        if input_start_time == "":
            if newtask:
                input_start_time is None
            else:
                input_start_time = NewOrEditedTask.GetStartTime()
            break
        else: #start time is not empty
            try:
                #check if format is correct, keep input_start_time as str
                input_start_time = date_time.fromisoformat(input_start_time)
                break
            except Exception as exc:
                print(str(exc))

    while  not abort:
        input_priority = input("Is priority? [Y/N]: ")
        abort = input_priority == cAbortEntry
        if abort: break
        if input_priority == "":
            if newtask:
                input_priority = False
            else:
                input_priority = NewOrEditedTask.GetPriority()
            break
        elif (isinstance(input_priority,str)) and (not input_priority.upper() in cYesSet) and (not input_priority.upper() in cNoSet):#validate if provided input is compatible with either Yes or No acceptable formats
            print("Wrong input!")
        else:
            break

    strStatuses = ""
    for stat in dictStatus.keys():
        if strStatuses != "":
            strStatuses += ", "
        strStatuses += stat

    while  not abort:
        input_status = input("status ["+ strStatuses + "]: ")
        abort = input_status == cAbortEntry
        if abort: break
        statusID = dictStatus.get(input_status, -1)# check if provided input_status is within dictorary, if no -1, if yes - status ID is returned
        if  statusID > -1:
            break
        else:
            print("Wrong input!")

    if not abort:
        NewOrEditedTask.UpdateTask(input_name, input_description, input_duration, input_start_time, input_priority, input_status)
        result = True
    else:
        print("Operation aborted!")

    return result     

def AddNewTask(DBaccess: DBhandler):
    NewTask = Task()

    if QueryForTaskDetails(NewTask, DBaccess.GetStatusDictionary()):
        results = DBaccess.AddTaskToDB(NewTask)

        if results[0]:
            print("Task added successfully to DB.")
        else:
            print("Error while adding task to DB: ", results[1])

def EditTask(DBaccess: DBhandler):
    while True:
        try:
            Task_ID = input("Enter task ID: ")
            Task_ID = int(Task_ID)
            break
        except:
            print("Task ID must be an Integer value!")

    EditedTask = Task(Task_ID)

    results = DBaccess.GetTaskFromDB(EditedTask)

    if results[0]:
        if QueryForTaskDetails(EditedTask,DBaccess.GetStatusDictionary()):
            results = DBaccess.UpdateTaskInDB(EditedTask)
            if results[0]:
                print("Task updated successfully to DB.")
            else:
                print("Error while updating task to DB: ", results[1])
    else:
        print("Error while editing task: ", results[1])   

def RemoveTask(DBaccess: DBhandler):
    while True:
        try:
            Task_ID = input("Enter task ID: ")
            Task_ID = int(Task_ID)
            break
        except:
            print("Task ID must be an Integer value!")

    results = DBaccess.RemoveTaskFromDB(Task_ID)
    
    if results[0]:
        print("Task successfully removed from DB.")
    else:
        print("Error while removing task from DB: ", results[1])

       
def DisplayTasksList(TasksList:Task = []):
    DispTask:Task = None
    if (not TasksList is None) and (len(TasksList) > 0):
        print("".center(125,"-"))
        print("| ID   | Name                | Start date time  | Duration | Status    | Description                                        |")
        print("".center(125,"-"))
        for DispTask in TasksList:
            DispTask.DisplayAsRow()
    else:
        print("No tasks found!")

def DisplayTasksSchedule(TasksList:Task = []):
    DispTask:Task = None
    CurrentDate:date_time = None

    if (not TasksList is None) and (len(TasksList) > 0):     
        for DispTask in TasksList:
            if (not DispTask.GetStartTime() is None):
                if (CurrentDate is None) or (CurrentDate.date() != DispTask.GetStartTime().date()):
                    CurrentDate=DispTask.GetStartTime().replace(hour=0, minute=0)
                    print(str(cWeekDays[CurrentDate.weekday()]).upper(), ":", CurrentDate.date().isoformat())
                    print("".center(117,"-"))
                    print("| ID   | Name                |Start time| Duration | Status    | Description                                        |")
                    print("".center(117,"-"))
                DispTask.DisplayAsRow(False)
    else:
        print("No tasks found!")

def DisplayCurrentWeek(DBaccess:DBhandler, TasksList:Task=[]):
    TasksList.clear()
    week_dates = CalculateStartAndEndWeekDate(date_time.now())
    results = DBaccess.GetTasksFromDB(TasksList, week_dates[0], week_dates[1])
    if results[0]:
        DisplayTasksSchedule(TasksList)
    else:
        print("Error: ", results[1])

def DisplayPreviousWeek(DBaccess:DBhandler, TasksList:Task=[]):
    TasksList.clear()
    week_dates = CalculateStartAndEndWeekDate(date_time.now()-time_delta(days=cDaysInWeek))
    results = DBaccess.GetTasksFromDB(TasksList, week_dates[0], week_dates[1])
    if results[0]:
        DisplayTasksSchedule(TasksList)
    else:
        print("Error: ", results[1])

def DisplayNextWeek(DBaccess:DBhandler, TasksList:Task=[]):
    TasksList.clear()
    week_dates = CalculateStartAndEndWeekDate(date_time.now()+time_delta(days=cDaysInWeek))
    results = DBaccess.GetTasksFromDB(TasksList, week_dates[0], week_dates[1])
    if results[0]:
        DisplayTasksSchedule(TasksList)
    else:
        print("Error: ", results[1])

def DisplayAllTasks(DBaccess:DBhandler, TasksList:Task=[]):
    TasksList.clear()
    results = DBaccess.GetTasksFromDB(TasksList, None, None)
    if results[0]:
        DisplayTasksList(TasksList)
    else:
        print("Error: ", results[1])

def UpdatePDFcontentWithTasksListTable(TasksList:Task, PDFcontent, CellStyle:ParagraphStyle, HeaderStyle: ParagraphStyle):
    #Create input data for PDF table
    Data = []
    Data.append([
        Paragraph("Start", HeaderStyle), 
        Paragraph("Name", HeaderStyle),
        Paragraph("Status", HeaderStyle), 
        Paragraph("Duration", HeaderStyle),
        Paragraph("Prio", HeaderStyle),
        Paragraph("Description", HeaderStyle)
        ])

    ExportTask:Task = None
    for ExportTask in TasksList:
        Data.append([
            Paragraph(ExportTask.GetStartDateTimeAsStr() if ExportTask.IsScheduled() else constNotScheduled, CellStyle),
            Paragraph(ExportTask.GetName(), CellStyle),
            Paragraph(ExportTask.GetStatus(), CellStyle), 
            Paragraph(str(ExportTask.GetDuration())+" min", CellStyle),
            Paragraph("Yes" if ExportTask.GetPriority() else "No", CellStyle),
            Paragraph(ExportTask.GetDescription(), CellStyle)
            ])

    #Define PDF table style
    PDFtable = Table(Data, colWidths=[80, 100, 60, 50, 30, 150], hAlign='LEFT')
    PDFtable.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4472C4')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#EEF2FF')]),
        ]))
    
    PDFcontent.append(PDFtable)
    
def UpdatePDFcontentWithTasksSchedule(TasksList:Task, PDFcontent, CellStyle:ParagraphStyle, HeaderStyle: ParagraphStyle, NormalStyle: ParagraphStyle):
    #Create input data for PDF table
    Data = []
    ExportTask:Task = None
    CurrentDate:date_time = None
    TabStyle = TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#52B473")),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#E3F8E9")]),
            ])
    TabColWidths = [40, 100, 60, 50, 30, 180]
    TabAlignment = "LEFT"
  
    for ExportTask in TasksList:
        if (not ExportTask.GetStartTime() is None):
            if (CurrentDate is None) or (CurrentDate.date() != ExportTask.GetStartTime().date()):
                if len(Data) > 0: #insert table for previous date (if exists)
                    PDFtable = Table(Data, colWidths= TabColWidths, hAlign=TabAlignment)
                    PDFtable.setStyle(TabStyle)                
                    PDFcontent.append(PDFtable)
                    Data.clear()
                #set new date and add it as paragraph
                CurrentDate=ExportTask.GetStartTime().replace(hour=0, minute=0)
                PDFcontent.append(Spacer(1, 10))  
                PDFcontent.append(Paragraph(str(cWeekDays[CurrentDate.weekday()]).upper() +  ", " + CurrentDate.date().isoformat(), NormalStyle))
                PDFcontent.append(Spacer(1, 5))
                #add header
                Data.append([
                    Paragraph("Start", HeaderStyle), 
                    Paragraph("Name", HeaderStyle),
                    Paragraph("Status", HeaderStyle), 
                    Paragraph("Duration", HeaderStyle),
                    Paragraph("Prio", HeaderStyle),
                    Paragraph("Description", HeaderStyle)
                    ])
             #add new row for given date
            Data.append([
                Paragraph(ExportTask.GetStartTimeOnlyAsStr(), CellStyle),
                Paragraph(ExportTask.GetName(), CellStyle),
                Paragraph(ExportTask.GetStatus(), CellStyle), 
                Paragraph(str(ExportTask.GetDuration())+" min", CellStyle),
                Paragraph("Yes" if ExportTask.GetPriority() else "No", CellStyle),
                Paragraph(ExportTask.GetDescription(), CellStyle)
                ])

    if len(Data) > 0: #insert table for last date (if exists)
        PDFtable = Table(Data, colWidths= TabColWidths, hAlign=TabAlignment)
        PDFtable.setStyle(TabStyle)                 
        PDFcontent.append(PDFtable)

def ExportToPDF(TasksList:Task, PageHeader: str, ExportAsSchedule:bool=False):
    try:
        #Resister fonts for PDF use
        pdfmetrics.registerFont(TTFont("Arial",FONTSfolder + "arial.ttf "))
        pdfmetrics.registerFont(TTFont("Calibri",FONTSfolder + "calibri.ttf"))
        pdfmetrics.registerFont(TTFont("Arial-Bold",FONTSfolder + "arialbd.ttf"))

        #Set Calibri as default font in each style
        DocStyles = getSampleStyleSheet()
        for DocStyle in DocStyles.byName.values():
            DocStyle.fontName = "Calibri"

        #Define style for table cells
        CellStyle = ParagraphStyle("cell", fontName="Arial", fontSize=8, textColor=colors.black, )
        #Define stle for 
        HeaderStyle = ParagraphStyle("header", fontName="Arial-Bold", fontSize=8, textColor=colors.white,)

        #Query for file name
        PDFpath = ""
        while True:
            PDFpath = input("Enter PDF export file name: ")
            if PDFpath == "":
                print("Name can not be empty!")
            else:
                break

        PDFpagecontent = []
        PDFpagecontent.append(Paragraph(PageHeader, DocStyles["Title"]))
        PDFpagecontent.append(Spacer(1, 12))
        if not ExportAsSchedule:
            UpdatePDFcontentWithTasksListTable(TasksList, PDFpagecontent, CellStyle, HeaderStyle)
        else:
            UpdatePDFcontentWithTasksSchedule(TasksList, PDFpagecontent, CellStyle, HeaderStyle, DocStyles["Normal"])

        Doc = SimpleDocTemplate(PDFpath, pagesize=A4)
        Doc.build(PDFpagecontent)

        print("Task list exported to: '" + PDFpath + "' file.")     

    except Exception as exc:
        print(str(exc))

def TaskManager():
    DBConnection = DBhandler(path)
    ListOfTasks:Task=[]
    PDFexportEnabled = False
    Header:str = ""
    ShowAsSchedule: bool = False

    if DBConnection.ConnectAndCheckDB():
        print("Connected to DB.")
        while True:
            PDFexportEnabled = len(ListOfTasks) > 0
            print("Task manager Main Menu, enter: ")
            print("1 - to add a task")
            print("2 - to delete a task")
            print("3 - to edit a task")
            print("4 - to display all tasks")
            print("5 - to display current week schedule")
            print("6 - to display previous week schedule")
            print("7 - to display next week schedule")
            if PDFexportEnabled: print("9 - export list of tasks to PDF")
            print("0 - to exit")

            choice = input("Select option: ")

            if choice == "1":
                AddNewTask(DBConnection)
                ListOfTasks.clear()

            elif choice == "2":
                RemoveTask(DBConnection)
                ListOfTasks.clear()

            elif choice == "3":
                EditTask(DBConnection)
                ListOfTasks.clear()

            elif choice == "4":
                Header = "List of all tasks"
                ShowAsSchedule = False
                print("\n"+Header)
                DisplayAllTasks(DBConnection, ListOfTasks)

            elif choice == "5":
                Header = "Current week schedule"
                ShowAsSchedule = True
                print("\n"+Header)
                DisplayCurrentWeek(DBConnection, ListOfTasks)

            elif choice == "6":
                Header = "Previous week schedule"
                ShowAsSchedule = True
                print("\n"+Header)
                DisplayPreviousWeek(DBConnection, ListOfTasks)

            elif choice == "7":
                Header = "Next week schedule"
                ShowAsSchedule = True
                print("\n"+Header)
                DisplayNextWeek(DBConnection, ListOfTasks)

            elif (choice == "9") and PDFexportEnabled:
                ExportToPDF(ListOfTasks, Header, ShowAsSchedule)

            elif choice == "0":
                print("Exiting task manager...")
                break
            else: 
                print("Invalid command!")
            print("")
    else:
        print("Failed to connect to DB!")
        print("DB file doesn't exists or incorrect data structure.")
        print("No active access to DB - exiting.")

#Main loop:
TaskManager()
