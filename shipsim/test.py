

class Parent:
  numlist: [int] = []


class ChildA(Parent):
  def __init__(self):
    self.val = 10

  def __new__(cls):
    cls.numlist = [1,2,3,4]

class ChildB(Parent):
  def __init__(self):
    self.val = 10
  def __new__(cls):
    cls.numlist = [5,6,7,8,9]


class ChildFactory:
  children = {"A" : ChildA(), 
              "B" : ChildB()}
  @classmethod
  def getChild(cls, name : str):
    return cls.children[name]
  

if __name__== '__main__':
  c = ChildFactory.getChild("A")
  print(c)
  print(c.numlist)
