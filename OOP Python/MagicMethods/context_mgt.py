"""
using with when accessing a file goes to call __enter__ 
once the block finishes, it then calls __exit__
"""

class TextFileManager:
    def __init__(self, filename, mode='a'):
        self.filename = self.construct_filename(filename)
        self.mode = mode
        self.file = None
        
    @staticmethod
    def construct_filename(filename):
        if not isinstance(filename, str):
            return "default.txt"
        return filename if filename.endswith(".txt") else f"{filename}.txt"
    
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file # creats a new txt file
    
    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()
            print("File closed!")
            
        if exc_type:
            print(f"an error was raised: {exc_type}\n{exc_value}\n\n{traceback}")
    
with TextFileManager(123) as file: #__enter__
    file.write("Writing new contents in the file created")
    file.write("New project")
    # __exit__ is executed at the end of the 