# 1-masala
'''
as_fayl = input("Asosiy fayl: ")
juftlar_fayli = input("Juft sonlar fayli: ")
toqlar_fayli = input("Toq sonlar fayli: ")

with open(as_fayl) as f:
    qator = f.read().split()
    sonlar = list(map(int, qator))

with open(juftlar_fayli, "w") as jf, open(toqlar_fayli, "w") as tf:
    for son in sonlar:
        if son % 2 == 0:
            jf.write(str(son) + "\n")
        else:
            tf.write(str(son) + "\n")
'''
# 2-masala
'''
with open("sonlar.txt") as f:
    sonlar = list(map(int, f.read().split()))

musbat = [s for s in sonlar if s > 0][::-1]
manfiy = [s for s in sonlar if s < 0][::-1]

with open("musbat.txt", "w") as m:
    for s in musbat:
        m.write(str(s) + "\n")

with open("manfiy.txt", "w") as mn:
    for s in manfiy:
        mn.write(str(s) + "\n")
'''
# 3-masala
'''
with open("real.txt") as f:
    a = list(map(float, f.read().split()))

print(sum(a) / len(a))

'''
# 4-masala
'''
with open("real.txt") as f:
    a = list(map(float, f.read().split()))

yigindi = sum(a[i] for i in range(0, len(a), 2))
print(yigindi)

'''
# 5-masala
'''
with open("sonlar.txt") as f:
    a = list(map(int, f.read().split()))

seriyalar = 1
for i in range(1, len(a)):
    if a[i] != a[i-1]:
        seriyalar += 1

print(seriyalar)

'''
# 6-masala
'''
with open("sonlar.txt") as f:
    a = list(map(int, f.read().split()))

natija = []
hisob = 1

for i in range(1, len(a)):
    if a[i] == a[i-1]:
        hisob += 1
    else:
        natija.append(hisob)
        hisob = 1

natija.append(hisob)

with open("yangi.txt", "w") as y:
    for s in natija:
        y.write(str(s) + "\n")

'''
# 7-masala
'''
with open("real.txt") as f:
    a = list(map(float, f.read().split()))

for i in range(1, len(a)-1):
    if a[i] < a[i-1] and a[i] < a[i+1]:
        print(a[i])
        break

'''
# 8-masala
'''
with open("real.txt") as f:
    a = list(map(float, f.read().split()))

for i in range(1, len(a)-1):
    if a[i] > a[i-1] and a[i] > a[i+1]:
        print(a[i])
        break

'''

# 9-masala
'''
with open("real.txt") as f:
    a = list(map(float, f.read().split()))

sana = 0
for i in range(1, len(a)-1):
    if (a[i] < a[i-1] and a[i] < a[i+1]) or \
       (a[i] > a[i-1] and a[i] > a[i+1]):
        sana += 1

print(sana)

'''

# 10-masala
'''
with open("real.txt") as f:
    a = list(map(float, f.read().split()))

indekslar = []
for i in range(1, len(a)-1):
    if a[i] > a[i-1] and a[i] > a[i+1]:
        indekslar.append(i)

with open("maks_indeks.txt", "w") as y:
    for s in indekslar:
        y.write(str(s) + "\n")

'''

# 11-masala

with open("real.txt") as f:
    a = list(map(float, f.read().split()))

indekslar = []
for i in range(1, len(a)-1):
    if (a[i] < a[i-1] and a[i] < a[i+1]) or \
       (a[i] > a[i-1] and a[i] > a[i+1]):
        indekslar.append(i)

indekslar.sort(reverse=True)

with open("ekstremum_indeks.txt", "w") as y:
    for s in indekslar:
        y.write(str(s) + "\n")
