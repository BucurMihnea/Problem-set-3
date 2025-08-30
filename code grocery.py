lisst = {
    
}

while True:
    ok = False
    x = input("")
    for i in lisst:
        if x == i:
            lisst[i] += 1
            ok = True
    if ok == False:
        lisst.update({x: 1}) 

item = list(lisst.keys())
item.sort()
sd = {i: lisst[i] for i in item}

for i in sd:
    print(str(sd[i]) + " " + i.upper())
    