
import random
count = 0

def code():
    a = {"HP":1,"MP":1,"ATK":1,"DEF":1,"SPD":1,"MAG":1}
    sum = 0
    for i in a:
        a [i] = random.randint(10,50)
        sum += a [i]

    a["Lv"] = sum//10
    return a
b = {"スライム":0,
     "hbvkubi":0,
     "jytrycjuvu":0,
     "お女jクォjq":0,
     "aqnoqa":0}  
for i in b:
    b[i] = code()
lv_list = sorted([b[m]["Lv"]for m in b],reverse=True)
dug = {}
c = 0
count = 0
for i in lv_list:
    if i not in dug:
        dug[i] = 0
    else:
        dug[i] += 1 
v = dug
dic = {}
c = 2
d = 0
count = 0
for k,v in dug.items():
    if v == 0:
        dug[k] = c
    else:
        dug[k] = c+0.5*v
        c+=v
    c+=1
for name in b:
    lv = b[name]["Lv"]
    b[name]["Odds"] = dug[lv]
for name, data in b.items():
    print(name, data)

def code2():
    monsters = ["モンスター1", "モンスター2", "モンスター3", "モンスター4", "モンスター5"]
    c = tuple(random.sample(monsters, 2))
    return c

e = code2()    
print(e)
def code3():
    f = 



