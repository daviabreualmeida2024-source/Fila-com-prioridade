#IMPORT
import time
#ARRAY LIST
class ArrayList:
    def __init__(self):
        self.MEMORY_SPACE = 10
        self.lastPosition = 0
        self.array = [None] * self.MEMORY_SPACE
        
    def get(self, position:int):
        if (position < 0 or position > (self.size() - 1)):
            raise IndexError("Index out of bounds exception")
        return self.array[position]
    
    def _updateRemoveArray(self, start: int, end: int):
        for index in range(start, end):
            self.array[index] = self.array[index + 1]
        self.lastPosition -= 1
        
    def _updateInsertArray(self, start: int, end: int):
        for index in range(start, end, -1):
            self.array[index] = self.array[index-1]
        self.lastPosition += 1
        
    def removeAll(self):
        self.lastPosition = 0
        
    def add(self, value):
        if (self.lastPosition == self.capacity()):
            self._resizeMemory()
        self.array[self.lastPosition] = value
        self.lastPosition += 1
        
    def insertAt(self, value, position:int):
        if (position < 0 or position > self.lastPosition):
            raise IndexError("Index out of bounds exception")
        if (self.lastPosition == self.capacity()):
            self._resizeMemory()
        self._updateInsertArray(self.lastPosition, position)
        self.array[position] = value
        
    def removeAt(self, position:int):
        if (position < 0 or position > (self.size()-1)):
            raise IndexError("Index out of bounds exception")
        copy = self.array[position]
        self._updateRemoveArray(position, self.size() - 1)
        return copy
    
    def remove(self):
        last = self.array[self.lastPosition - 1]
        self.lastPosition -= 1
        return last
    
    def capacity(self):
        return len(self.array)
    
    def size(self):
        return self.lastPosition
    
    def print(self):
        for position in range (0, self.lastPosition):
            print(self.array[position])


    def _resizeMemory(self):
        print("Mais memoria man")
        newArray = [None] * (self.capacity() * 2)
        for position in range(self.capacity()):
            newArray[position] = self.array[position]
        self.array = newArray
#FILA COM PRIORIDADE
class priority_queue:
    def __init__ (self):
        self.queue = ArrayList()
        self.id = 0
        self.priority_calls = 0
    
    def add_user (self, name:str, age:int, special_condition:bool):

        if special_condition == True:
            priority = 2
        elif age >= 60:
            priority = 1
        else:
            priority = 0

        user = [name, age, special_condition, priority, self.id]
        self.id += 1

        position = self.organize_the_queue(priority)

        self.queue.insertAt(user, position)

    def organize_the_queue(self, priority:int):
        position = 0

        while position < self.queue.size():
            current = self.queue.get(position)

            if priority > current[3]:
                break

            position +=1
        
        return position

    def call_next(self):
        if self.queue.size() == 0:
            print("Fila vazia")
            return

        if self.priority_calls >= 3:
            for i in range(self.queue.size()):
                user = self.queue.get(i)
                if user[3] == 0:  
                    self.queue.removeAt(i)
                    print(f"Chamando (comum): {user[0]}")
                    self.priority_calls = 0
                    return

        user = self.queue.removeAt(0)

        if user[3] > 0:
            self.priority_calls += 1

        print(f"Chamando: {user[0]}")

    def show_queue(self):
        for i in range(self.queue.size()):
            user = self.queue.get(i)
            print(user[0])

fila = priority_queue()

fila.add_user("João", 25, False)      
fila.add_user("Maria", 70, False)     
fila.add_user("Carlos", 40, True)     
fila.add_user("Ana", 65, False)      
fila.add_user("Beatriz", 30, False)     
fila.add_user("Roberto", 80, True)     
fila.add_user("Fernanda", 22, True)    

print("MOSTRANDO A FILA\n")
fila.show_queue()
print("\nCHAMANDO\n")
time.sleep(2)
fila.call_next()
time.sleep(2)
fila.call_next()
time.sleep(2)
fila.call_next()
time.sleep(2)
fila.call_next()
time.sleep(2)
print("\nMOSTRANDO A FILA\n")
fila.show_queue()
time.sleep(2)
print("\nUSUARIO ADICIONADO\n")
fila.add_user("Jonathan", 60, False)
time.sleep(2)
print("\nCHAMANDO\n")
fila.call_next()
time.sleep(2)
print("\nMOSTRANDO A FILA\n")
fila.show_queue()