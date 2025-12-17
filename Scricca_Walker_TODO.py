import sys
import json
#Turns list of arguments into a dictionary 
def dict(self):
    return {'id' : self.id, 'category': self.category, "description" : self.description, "status": self.status}

#Defines the class used to store information about items on the list
class item:
    def __init__(self, id, category, description, status):
        self.id = id
        self.category = category
        self.description = description
        self.status = status

#Changes the status of an item 
def modify():
    with open ('TODO.json') as f:
        dicts = json.load(f)
        dicts['status'] = sys.argv[2]
    with open ('TODO.json', 'w') as d:
        json.dump (dicts, d)

#Adds an item to the list
def add(dict1):
    with open ('TODO.json', 'w') as r:
            json.dump (dict1, r)


#Checks what to do based on how many arguments are passed
if len (sys.argv) == 2:
    with open ('TODO.json') as k:
          read = json.load(k)
          print (read)
elif len(sys.argv) == 3:
     modify()
elif len(sys.argv) == 5:
    task1 = item(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
    dict1 = dict(task1)
    add (dict1)
elif len (sys.argv) == 6:
     with open (sys.argv[1], 'w') as z:
          task2 = item(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
          dict2 = dict(task2)
          json.dump (dict2, z)