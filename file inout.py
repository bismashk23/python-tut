# f=open("demo.txt","r")
#------------ reading files using r mode ----------------
""" data=f.read() #reads entire file
print(data)
print(type(data)) """

""" data=f.readline() #readline reads one line at a time
l2=f.readline()
print(data)
print(l2) """

#---------- writing and append modes -----------
""" f=open("demo.txt","w") #write mode, this also truncates the file, meaning deleted the content to overewrite it
f.write("next i want to learn java and javascript.") """

""" f=open("demo.txt","a") #append mode
f.write("\nthen i'd like to build projects.")
#both append and write modes create the file if it doesnt exist.
f.close() """

""" # ------ with syntax -------
with open("demo.txt","r") as f:
    data=f.read()
    print(data) #with syntax automatically closes the file

with open("demo.txt","w") as f:
    f.write("new data added \n using with syntax.") """

""" deleting a file using os module.
import os

os.remove("sample.txt") """

# qs.1. write the file content as it is shown
""" with open("practice.txt","w") as f:
    f.write("hello,this is practice solving\nin Java and\n")
    f.write("we are learning\nJava programming.") """

# qs.2. replace all occurrences of java with python
""" with open("practice.txt","r") as f:
    data=f.read()

new=data.replace("Java","Python") #for storing the new data
print(new)

#to overwrite the existing file 
with open("practice.txt","w") as f:
    f.write(new) """

# qs.3. search if word 'learning' exists in the file or not
word="learning"

with open("practice.txt","r") as f:
    data=f.read()
    if (data.find(word)!=-1):
        print("word found")
    else:
        print("not found")

if word in data:
    print('found')