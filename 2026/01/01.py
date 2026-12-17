import os
id={}
with open("01/input.txt") as file:
    while line := file.readline():
        if line.rstrip() not in id:
            id[line.rstrip()]=1
        else:
            id[line.rstrip()]+=1
ids={k: v for k, v in sorted(id.items(), reverse=True, key=lambda item: item[1])}
print(ids)
mult=1
n=0
for k,v in ids.items():
    print(k)
    mult*=int(k)
    n+=1
    if n==3:
        break 
print(mult)