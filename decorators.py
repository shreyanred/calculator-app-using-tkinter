'''
3. property Decorators (@ property):
The @ property decorator is one of the most powerful tools in the Python for Encapsulation. It allows you to define a method that can be accessed like a normal
attribute(using dot notation), while giving you the power to add logic behind the scenes.

Normally, if you have a class attribute, anyone can change it to anything. For example, if you have a price attributes, a user could accidentally set it to a
negetive number.

The @ property decorator solves this by providing three components:

Component       property        Purpose

Getter          @property       Allows you to read the value, usually return a "protected" variable (like_value).

Setter          @name.setter    Allows you to write/change the value. This is where you put validation logic.

Deleter         @name.deleter   Allows you to clean up when attribute is deleted using del.
'''
#Example 1:
'''class SimpleAccount:
    def __init__(self, owner, balence):
        self.owner = owner
        self.balence = balence = balence #we can direct access this attribute

acc = SimpleAccount("ABC", 1000)
print(f"Balence for {acc.owner} is {acc.balence}")
acc.balence = 5000
print(f"Balence for {acc.owner} is {acc.balence}")
acc.balence= "Zero"
print(f"Balence for {acc.owner} is {acc.balence}")'''

#Example 2:
class SecureAccount:
    def __init__(self, owner, balence):
        self.owner = owner
        self.balence = balence

    #1. The gatter allows us to see balence    
    @property
    def balence(self):
        return self._balence
    
    #2. The Setter: which will block invalid data
    @balence.setter
    def balence(self, amount):
        if not isinstance(amount,(int, float)):
            print(f"Error: Balence must be a number, not {type(amount).__name__}")
            return
        
        if amount < 0:
            print(f"ERROR: Cannot set a negetive balence of {amount}!")
            return
        
        #if rules pass, update the hidden variables
        self._balence = amount
        print(f"Balence successfully updated to {amount}")

safe_acc = SecureAccount("ABC", 1000)
print(f"Intial Balence for {safe_acc.owner} is {safe_acc.balence}")

safe_acc.balence = -5000
safe_acc.balence = "Free"
safe_acc.balence = 10000
print(f"Updated Balence for {safe_acc.owner} is {safe_acc.balence}")
