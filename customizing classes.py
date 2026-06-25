'''
Customizing Classes with Special Methods:
1. Magic / Dunder Methods:
Magic methods (or Dunder Methods, short for Double Underscore) are predefined methods in python that start and end with double underscore.
    Purpose: They are never called directly by the devoloper. Instead they are hooks that python interpreter uses to execute specific behaviour when certain syntax
            is encountered.
    Mechanism: When you use an operator (+), a build -in function(__add__) gets executed. The interpreter automatically calls the corresponding dunder method on 
            your object.
    Benefits: They allow your custom object to behave just like built-in types, enhancing readability and intergrating you classes into the python ecosystem.
'''
'''class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)
    
v1 = Vector2D(1, 2)
v2 = Vector2D(3, 4)
v3 = v1 + v2
print(f"Result: {v3.x}, {v3.y}")'''

'''
2. Special Methods: __init__, __new__, __str__, __repr__
These are three of the most fundamental dunder methods for controlling object creation ad debugging output.
A. __init__(self, ...) (Initialization)
    Purpose: The constructor initializer. It sets the initial state of a new object after it has been created by __new__.
    Trigger: Called when you instantiate a class (when we create a object).

B. __str__(self, ...) (Informal String Representation)
    Purpose: To define a readable, user-friendly string representation of an object, This is what you how to an end-user.
    Trigger: Called by print(obj), str(obj), or when an object is converted to a string in f-strings.

C. __repr__(self, ...) (Formal String Representation)
    Purpose: To define a detailed, unambiguous, devoloper focused string representation. Ideally it should be executed code that can object.
    Trigger: Called by repr(obj) and when the object is displayed in an interactive shell or debugger.
    '''

'''class APIResponse:
    def __init__(self, status_code, data_payload):
        self.status_code = status_code
        self.data_payload = data_payload

    def __str__(self):
        return f"Response Status: {self.status_code} (Data available: {len(self.data_payload.keys())})"
    
    def __repr__(self):
        return f"APIResponse(status_code={self.status_code},data_keys={list(self.data_payload.keys())})"
    
response = APIResponse(200, {'id': 10, 'user':'abc', 'role': 'admin', })
print(f"Print Output: {response}")
print(f"Debugger Output: {repr(response)}")'''

'''
3.Operator Overloading:
Operator overloading is the process of defining custom behaviour for standard python operator (+, -, *, ==, >, [], etc...) when used with you custom class objects
    Mechanism: You implement the corresponding dunder method (eg. __add__, __sub__, __mul__, etc...)
    Benefits: Allows your custom objects to be used in natural, mathematical, expressions, making, the code iniative and readable.

Example Code:
'''
'''class Price:
    def __init__(self, amount, currency="EUR"):
        self.amount = amount
        self.currency = currency

    def validate_currency(self, other):
        if self.currency != other.currency:
            raise ValueError("Currency mismatch")
        
#Operator Overloadin
    def __sub__(self, other):
        self.validate_currency(other)
        return Price(self.amount - other.amount, self.currency)
    
    def __mul__(self, other):
        if not isinstance(qty, (int, float)):
            raise TypeError("You can only multiply Price by number. ")
        return Price(self.amount * other.amount, self.currency)
    
    def __lt__(self, other):
        self.validate_currency(other)
        return self.amount < other.amount
    
    def __str__(self):
        return f"Rs. {self.amount:.2f}{self.currency}"
    
base_price = Price(1200, "EUR")
discount = Price(150, "EUR")
shipping = Price(50, "EUR")

total_price = base_price + shipping
print("Base + shipping: ", total_price)

final_price = total_price - discount
print("After discount Price: ", final_price)

qty = 3
bulk_price = final_price + qty
print(f"Price for {qty} item: ", bulk_price)

print("Is base price cheaper than final price: ", base_price < final_price)'''

'''
3. Comparision operators
'''

'''class Task:
    def __init__(self, name, priority):
        self.name = name
        self.priority = priority

    def __repr__(self):
        return f"Task('{self.name})', Priority = {self.priority}"
    
    def __eq__(self, other):
        if not isinstance(other, Task):
            return self.name == other.name and self.priority == other.priority
        return self.name == other.name and self.priority == other.priority
    
    def __lt__(self, other):
        if not isinstance(other, Task):
            return NotImplemented
        return self.priority < other.priority
    
    def __gt__(self, other):
        if not isinstance(other, Task):
            return NotImplemented
        return self.priority > other.priority
    
t1 = Task("Critical Bug", 1)
t2 = Task("Low Priority feature", 4)
t3 = Task("Medium feature", 3)

print(f"t1 == t3: {t1==t3}")
print(f"t2 > t3: {t2 > t3}")
print(f"t1 < t2: {t1 < t2}")

tasks = [t1, t2, t3]
tasks.sort()
for task in tasks:
    print(f" - {tasks}")'''

'''
5. context manager: (enter and exit)
a context manager is an object that contains resource allocation and deallocation. It ensures that a resource (like file handle, database connection or lock) is
properly cleaned up after its use, even if error occurs.

The with statement guarentees that pair of related operations will be executed. The interpreter precisely maps the with statement to the two special methods in
your programs class:__enter__ and __exit__

    Mechanism: The class must implement two methods:
        1.__enter__(self): Called when execution enters the with block (weather normally or due to an exception). It handles cleanup, closing connections, and
        suppressing exceptions.
'''

'''class DBconnector:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None
    
    def __enter(self):
        print(f"[Enter] Opening connection to {self.db_name}")
        self.connection = f"Connection object for {self.db_name}"
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            print("[EXIT] Closing connection to {self.db_name}")
        if exc_type:
            print("An error occured insidecthe block: {exc_val}")
        return False
    
print("The context manager")
with DBconnector("Production_db") as db:
    print(f"Inside block: Performing query using {db}")
print("Context block ended")'''

'''
6. len, getitem, delitem, Container method: contains()
These special methods are often called collection or qequence protocols. By implementing them, you allow your custom objects to act like Built-in python list or
dictionaries. This makes you code more "pythonic" because other devolopers can use familier syntax len[obj] with your custom classes.
'''

'''class DeviceInventory:
    def __init__(self):
        self.devices = {}

    def __len__(self):
        return len(self, devices)
    
    def __getitem__(self, devices):
        if device_id not in self.devices:
            raise KeyError(f"Device ID {device_id} not found in Inventory.")
        return self._devices[device_id]
    
    def __setitem__(self, device_id, info):
        if not isinstance(info, dict) or "status" not in info:
            raise ValueError("Invalid device info format. Must include 'status.'")
        print(f"Registration device {device_id}...")
        self._devices[device_id] = info

    def __delitem__(self, device_id):
        print(f"Removing device{device_id} from the system")
        del self._device[device_id]
    
    def __contains__(self._device_id):
        return device_id in self._devices
    
inventory = DeviceInventory()

inventory["Dev=001"] = {"status": "online", "type": "sensor"}
inventory["Dev=001"] = {"status": "ofline", "type": "camera"}

print(f"Current Inventory Count: {len(inventory)}")

#Using __contains__ (the in keyword)
if "Dev-001" in inventory:
    data = inventory["Dev-001"]
    print(f"Device 001 Info: {data}")

#Using __delitem__
del inventory["Dev-002"]

print(f"final Count: {len(inventory)}")'''

'''
2. Name mangling with double underscore(__)
name manging is one of the most misunderstood future. often people think it is used to create "private" variables. But it's true purpose is much more specific
preventing name clashes in inheritance hierarchies.

When you prefix a class attribute with at least two leading underscore and at most one trailing underscore, python automatically rewrites the name to include
the class name as a prefix.

When inheritance sees a double underscore attribute inside a class, it transforms it using this formula: _ClassName__(AttributeName):

Why do this?
Imagine a Base class and a subclass. If both use an attribute with the same name for different purpose, the subclass might accidentally overwrite the base class's
internal data. Name mangling ensures that even if both classes use __id, they are stored seperatly in memory as __Base__id and _sub__id.
'''

class BaseRecord:
    def __init__(self, system_id):
        self.__id = system_id

    def get_system_id(self):
        return self.__id
    
class UserAccount(BaseRecord):
    def __init__(self, system_id, badge_number):
        super().__init__(system_id)

        self.id = badge_number

    def get_badge_number(self):
        return self.id
    
user = UserAccount(system_id= "SYS-33_ID", badge_number = 5001)

print(f"System ID: {user.get_system_id()}")
print(f"Badge ID: {user.get_badge_number()}")

print(user.__dict__)