file=open('file_handling_operations_part2.txt')
counter=0
content=file.read()
colist=content.split("\n")
for i in colist:
    if i:
      counter +=1
print("no. of lines:")
print(counter)


with open('file_handling_operations.txt2','w') as file:
  file.write("i love coding")
file.close()

with open('file_handling_operations.txt2','r') as file:
    data=file.readlines()
    for line in  data:
        word=line.split()
        print(word)
file.close()