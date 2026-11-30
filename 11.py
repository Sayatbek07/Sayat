import re

f = open("mailbox.txt", "r")
s = f.read()
f.close()

a = re.findall(r"Cyrus (v\d+\.\d+\.\d+)", s)

f = open("output.txt", "w")
for x in a:
    f.write(x + "\n")
f.close()

print("Дайын!")