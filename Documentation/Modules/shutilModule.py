'''Shutil Module in Python:
Shutil is a Python module that provides a higher level interface for working with file and directions. The name "shutil" is short for shell utility. It provides a convenient and efficient way to automate tasks that are commonly performed on files and directories. In this repl, we'll take a closer look at the shutil module and its various functions and how  they can be used in Python.

Importing shutil:
The syntax for importing the shutil module it as follows: '''
import shutil

'''Functions:
The following are some of the most commonly using functions in the shutil module:

-> shutil.copy(src,dst): This function copies the files located at src to a new location specified by dst. If the destination location already exists, the original file will be overwritten.

->shutil.copy2(src,dst): This function is similar to shutil.copy, but is also preserves more metadata about the original file, such as the timestamp.

-> shutil.copytree(src, dst): This function recursively copies the directory located at src to new location specified by dst. If the destination located already exists, the original directory will be merged with it.

-> shutil.move(src, dst): This function moves the located at src to a new location speccified by dst. This function is equivalent to renaming a file in most cases.

-> shutil.retree(src, dst): This function recursively deletes the directory located at path, along with all its contents. This function is similar to using the rm -rf command in a shell. 

'''