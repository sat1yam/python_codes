#!/usr/bin/env python3
import os
print("This is file management script")
print('*' * 30)
print('')

## Enter file name and mode
filename=input("Enter the file name:")
filemode=input("Enter the file mode you want to open(r, w, a, r+, w+, a+):")

custom_file=open(filename, filemode)
for line in custom_file:
    print(line)
custom_file.close()


##Appending extra line
print('')
print('*' * 30)
print('')   
print('adding some lines')
extraline=input("Enter the line you want to add:")
custom_file=open(filename, 'a')
custom_file.write('\n')
custom_file.write(extraline)
custom_file.close() 

## removing file
fileremove=input("Do you want to remove the file (y/n):")
if fileremove=='y':
    os.remove(filename)
    print("File removed successfully.")
else:
    print("File not removed.")