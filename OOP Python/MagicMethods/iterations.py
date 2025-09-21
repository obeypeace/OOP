# __iter__ : requires __next__ to work
#__next__


class Store:
    def __init__(self, items: list[str]):
        self.items = items
        self.counter = 0
        
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.counter > len(self.items) - 1:
            raise StopIteration
        current = self.counter
        self.counter += 1
        return self.items[current]
    
my_Store = Store(["alley", "back", "search"])
for i in my_Store:
    print(i)