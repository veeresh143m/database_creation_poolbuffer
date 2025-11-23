'''to create a database class and create the pool_buffer class,
 we implement the database class then use pool_buffer class, 
 pool_buffer class  works like a teporary area,database class works permanent area'''

import time
class create_db:
    def __init__(self):
        self.dic = {}
        self.auto = 1
    def insert(self, data):
        pk = self.auto
        self.dic[pk] = data
        self.auto += 1
    def update(self, key, value):
        if key in self.dic:
            self.dic[key] = value
    def select(self):
        return self.dic
class pool_buffer(create_db):
    def __init__(self):
        super().__init__()
        self.stack = []
    def add_data(self, data):
        self.stack.append(data)
    def update_data(self, index, new_value):
        if 0 <= index < len(self.stack):
            self.stack[index] = new_value
        time.sleep(5)
        return self.stack
p = pool_buffer()
# Initial buffer data
p.add_data(('ram', 22, 'python developer'))                     # index 0
p.add_data([('rahul ravi chandran', 33, 'UI')])                 # index 1
# Insert into main DB
p.insert(p.stack[0])
p.insert(p.stack[1])
print("Before:", p.select())
# Update buffer second data
p.update_data(1, [('john', 45, 'java')])
# Update database second record
p.update(2, p.stack[1])
print("After:", p.select())