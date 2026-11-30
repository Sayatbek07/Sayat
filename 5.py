f = open("mailbox.txt", "r")
s = f.read()
f.close()

a = open("output.txt", "w")

for x in s.splitlines():
    if "X-DSPAM-Confidence:" in x:
        b = x[s.find(":") + 1:]
        a.write(b.strip() + "\n")

a.close()
print("Done!")