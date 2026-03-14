
file = open('Codingal.txt','r')
counter = 0
contant = file.read()

CoList = contant.split("\n")

for i in CoList:
    if i:
        counter += 1

print("this is the number od line in this file")
print(counter)