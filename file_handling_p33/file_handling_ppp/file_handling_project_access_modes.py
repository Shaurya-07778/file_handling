file_read = open('file_handling_project_access_modes.txt','r')
print("file in read mode - ")
print(file_read.read())
file_read.close()

file_write = open('file_handling_project_access_modes.txt','w')
print("file in write mode - ")
file_write.write("i love coding")
file_write.close()

file_append = open('file_handling_project_access_modes.txt','a')
file_append.write("\n file in append mode")
file_append.write("i love coding.")
file_append.close()