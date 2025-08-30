dt = input("Date: ")
cal = dt.split("/")
if cal[0] == dt:
    cal = dt.split(" ")
    
mon = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

ok = False
for i in range(len(mon)):
    if mon[i] == cal[0]:
        m = str(i)
        ok = True
        break
    
if ok == False:
    m = cal[0]
    
if int(m) < 10:
    m = "0" + m

if int(cal[1]) < 10:
    cal[1] = "0" + cal[1]
    
print(cal[2] + "-" + str(m) + "-" + cal[1])
    