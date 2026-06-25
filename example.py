class PointCondition:
    def check(self, x, y):
        raise NotImplementedError("Subclasses must override check method")
    
class Q1(PointCondition):
        def check(self, x, y\9):
            if x>0 and y>0:
                return ("This is a Q1 class.")
        
class Q2(PointCondition):
    def check(self, x, y):
        if x<0 and y>0:
            return ("This is Q2 class.")

class Q3(PointCondition):
    def check(self, x, y):
        if x<0 and y<0:
            return ("This is a Q3 class.")
        
class Q4(PointCondition):
    def check(self, x, y):
        if x>0 and y<0:
            return ("This is a Q4 class.")

class origin(PointCondition):
    def check(self, x, y):
        if x==0 and y==0:
            return ("This is Origin.")
        
class XAxis(PointCondition):
    def check(self, x, y):
        if x == 0 and y != 0:
            return "Point belongs to X axis."
        
class YAxis(PointCondition):
    def check(self, x, y):
        if x != 0 and y == 0:
            return "Point belongs to Y axis."
        
x = int(input("Enter X: "))
y = int(input("Enter Y: "))

classes = [Q1(), Q2(), Q3(), Q4(), origin(), XAxis(), YAxis()]

for obj in classes:
    result = obj.check(x, y)
    if result:
        print(result)
        break