#print("Hello World")

#this is single line comment

"""
this is multiple line comment
"""

"""
variable declaration rule:
1. variable name should be meaningful
2. variable name should not start with number
3. variable name should not start with special character
4. variable name should not contain space
5. variable name should be case sensitive
6. variable name should be unique
7. variable name should not be reserved keyword
8. variable name should be start with letter or underscore
9. variable e only _ or letters allows
"""


"""
data types:
1. numeric
    . integer ex: 11
    . float ex: 11.1
    . complex ex: 11+1j
2. string ex: "hello"
3.sequence
    * list ex: [1,2,3] or ["a","b","c"] 
        . list is mutable
        . list is ordered
        . list can contain duplicate values
        . list can contain different data types
    * tuple ex: (1,2,3) or ("a","b","c")
        . tuple is immutable
        . tuple is ordered
        . tuple can contain duplicate values
        . tuple can contain different data types
    * range ex: range(1,10) or range(1,10,2)
        . name = range(1,10)
        .print(name)
        .print(name[0])
        .print(*name)
        .print(*range(1,10))
        .print(*range(1,10,2))
        .print(*range(3)) or 0,1,2
4. boolean ex: True or False
5. none ex: name = None

6. mapping
    * set ex: {1,2,3} or {"a","b","c"}
        . set is mutable
        . set is unordered
        . set can not contain duplicate values
        . avoid duplicate values
        . set can contain different data types

    * frozenset ex: frozenset({1,2,3}) or frozenset({"a","b","c"})
        . frozenset is immutable
        . frozenset is unordered
        . frozenset can not contain duplicate values
        . frozenset can contain different data types

    * dictionary ex: {"a":1,"b":2,"c":3}
        . dictionary is mutable
        . dictionary is unordered
        . dictionary can contain duplicate values
        . dictionary can contain different data types

"""



"""
check data type:
1. type(name)
"""


"""
immutable:
1. tuple
2. string
3. frozenset

mutable:
1. list
2. set
3. dictionary
"""


"""
print memory location:
1.id(name)
2. print(id(name))
"""


"""
type casting:
*explicit type casting
1. int(name)
2. float(name)
3. str(name)
4. complex(name)
5. bool(name)
6. list(name)
7. tuple(name)
8. set(name)
9. frozenset(name)
10. dict(name)

*implicit type casting
automatically convert one data type to another data type
"""


"""
user input:
1. input()
2. name = input("Enter your name: ")
3. print(name)
"""


"""
with means to open a file and close a file
"""
# with open("example.txt","w") as f:
#     f.write("Hello World 2")


"""
read file:
1. f = open("example.txt","r")
2. print(f.read())
3. f.close()
4. with open("example.txt","r") as f:
    print(f.read())
"""

# with open("example.txt","r") as f:
#     content = f.read()
#     print(content)

"""
rename file:
1. import os
2. os.rename("example.txt","example2.txt")
"""

"""
delete file:
1. import os
2. os.remove("example2.txt")
"""

"""
copy file:
1. import shutil
2. shutil.copy("example.txt","example3.txt")
"""

"""
move file:
1. import shutil
2. shutil.move("example3.txt","example4.txt")
"""


""" 
create directory:
1. import os
2. os.mkdir("example")
"""

"""
delete directory:
1. import os
2. os.rmdir("example")

"""

""" 
rename directory:
1. import os
2. os.rename("example","example2")
"""

"""
list directory:
1. import os
2. os.listdir()
"""

"""
check if file exists:
1. import os
2. os.path.exists("example.txt")
"""

"""
create a zip file:
1. import zipfile
2. with zipfile.ZipFile("example.zip","w") as f:
    f.write("example.txt")
    f.write("example2.txt")
    f.write("example3.txt")
zip file is a file that contains multiple files

"""

"""
extract zip file:
1. import zipfile
2. with zipfile.ZipFile("example.zip","r") as f:
    f.extractall()
    extracted_files = f.namelist()
zip file is a file that contains multiple files

"""

"""
make zip from directory :
1. import shutil
2. shutil.make_archive("new","zip","newFolder")
"""

"""
csv file:
1. import csv
2. with open("example.csv","w") as f:
    writer = csv.writer(f)
    writer.writerow(["name","age"])
    writer.writerow(["John",20])
    writer.writerow(["Jane",21])
"""
# import csv

# data = [
#     ["name","age"],
#     ["John",20],
#     ["Jane",21],
#     ["Jill",22],
#     ["Jack",23]
# ]

# with open("new.csv","w") as f:
#     writer = csv.writer(f) #object csv file
#     writer.writerows(data)

"""
read csv file:
1. import csv
2. with open("example.csv","r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
"""

# import csv

# data = []

# with open("new.csv","r") as f:
#     content = csv.reader(f)

#     # for row in content:
#     #     print(row)

#     for row in content:
#         data.append(row)

# print(data)

"""
function:
1. 
def say_hello():
    print("Hello World")
say_hello()

"""