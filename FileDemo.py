file = open("Courses.txt","a")

file.write("java\n")
file.write("python\n")
file.write("java\n")
file.write("java\n")
file.write("aws\n")
file.close()
print("create file successfully")


#---------------#

fi =open("Courses.txt","r")

data =fi.read()

print(data)

fi.close()


