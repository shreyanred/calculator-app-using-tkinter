'''MRO (Method Resolution Order)

Python follows: C3 linearization algorithm
Order of Search:
    The current class
    Parent class from left to right
    Recursively all ancestors
    Stop when method is found'''