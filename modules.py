'''
Introduction to Modules

1. Module Overview:
A Module in Python is a single file (.py) that contains related code, such as:
    functions
    classes
    variables

Modules are used to organize large programs into smaller, managable and reusable parts.

In real-world software devolopment, applications are never written in a single file instead they are divided into multiple modules they each module handle
specific responsibility.

2. Module Concept & Creating modules:
The main concept behind modules is ecapsulation and seperation of concerns.
Modules:
        Prevent code duplication
        Avoid name conflicts using namespaces
        Improves readability and structure

When modules is imported:
        Python loads it only once
        The module's code is stored in memory
        All future imports reuse the same module

This makes program efficient and scalable.
 
3. Module Benefits:
Module provide the following benefits:
        Reusability: some module can be used in many programs
        Maintainability: fix some code in one place
        Readability: clean and structured programs
        Scalability: large applications are possible
        Team Collaboration: different teams work on different modules without modules, enterprise-level software cannot exist.c
 
4. Import and from Import
Import Statement:

The import statement is used to import an entire module into the current program.

When module is imported:
        Python loads the module only once
        All its members are accessed using the module name (namespace)
This helps avoid name conflicts and improves code clarity.
 
5. from import statementand import specific fuction
The from module import name statement allows importing specific members directly from a module.
After importing, the module name is not required to access those members.
This makes code shorter and cleaner, but increases the risk of name of collision.

Python allows importing only the required fuctions from a module instead of the entire module:
        Reduce namespace clutter
        Improves readability
        Slightly improves when only a few utilities are needed
 
6. Importing All (Not recommended)
Example: 
        from math import *
        print(factorial(5))
        print(ceil(4.2))
        print(floor(4.7))
        print(reminder(52, 5))
Avoid in professional code
Hard to track function origin

7. Import aliases:
Import aliases allow devolopers in rename modules or functions while importing using as:
        Module name are long
        Naming conflicts exist
        Code reusability needs improvement

Conclusion of topic:
import style            Usage
import module           Access using modules
from module import name Access direct functions
from module import *    Not recommended (used to import all fuctions of module)
as                      Alias for clarity
'''
'''
1. Check all available modules:
help("modules)

2. Check all functions/attributes of a speciifc module:
import math
print(dir(math))

3.Check all keywords of python
import keyword
print(keyword.kwlist)

4. Check only built-in modules
import sys
print(sys.builtin_module_names)
'''