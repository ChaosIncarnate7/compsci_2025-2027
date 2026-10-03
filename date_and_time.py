from datetime import datetime as DT, timedelta as TD

cTimeSep = " "
cTimeSpec = "minutes"
cDaysInWeek = 7

x = DT(2026,10,2,15,2) 

s = x.isoformat(cTimeSep)

y = DT.fromisoformat(s)

z = DT.fromisoformat("2026-10-05 14:15")

a = DT.now().replace(microsecond=0,second=0)

b= a + TD(minutes=120)

DateNow = DT.now().replace(hour=0, minute=0, microsecond= 0, second =0)
CurrenWeekStart = DateNow - TD(days = DateNow.weekday())
CurrenWeekEnd = CurrenWeekStart + TD(days = cDaysInWeek)

def CalculateStartAndEndWeekDate(AnyDate: DT):
    WeekStartDate = AnyDate.replace(hour=0, minute=0, microsecond= 0, second =0) - TD(days = AnyDate.weekday())
    WeekEndDate = WeekStartDate + TD(days = cDaysInWeek)

    return ([WeekStartDate,WeekEndDate])

print(x)
print(s)
print(y.isoformat(cTimeSep,cTimeSpec))
print(z.isoformat(cTimeSep,cTimeSpec))
print(a.isoformat(cTimeSep,cTimeSpec))
print(b.isoformat(cTimeSep,cTimeSpec))
print(DateNow)
print(CurrenWeekStart)
print(CurrenWeekEnd)
print(CalculateStartAndEndWeekDate(DT.now()))