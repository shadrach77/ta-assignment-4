class Person:

  def __init__(self, name):
    self.__name = name
  
  def getName(self):
    return self.__name
  
class Teacher(Person):
  pass

class Student(Person):
  pass

class School:
  def __init__(self, schoolName, people):
    self.__schoolName = schoolName
    self.__people = people

  def getSchoolName(self):
    return self.__schoolName

  def getPeople(self):
    return self.__people

class Club:
  def __init__(self, schoolName, clubName, clubMembers):
    self.__schoolName = schoolName
    self.__clubName = clubName
    self.__clubMembers = clubMembers

  def getSchoolName(self):
    return self.__schoolName
  
  def getclubName(self):
    return self.__clubName
  
  def getClubMembers(self):
    return self.__clubMembers()

person1 = Teacher("Mario")
person2 = Teacher("Luigi")
person3 = Student("Yoshi")
person4 = Student("Toad")

school1 = School("Mushroom Academy", [person1, person2, person3, person4])

club1 = Club("Mushroom Academy", "Mario Kart Racing Club", [person1, person3])

# 1. Inheritance
# 2. Composition
# 3. Already implemented in code above