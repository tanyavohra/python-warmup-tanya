class Movie:
    moviestyle="Bollywood"
    def __init__(self, new_name, new_director):
        self.name = new_name
        self.director = new_director
 
    
    def print_info(self):
        print(f"<<{self.name}>> by {self.director}")

obj1=Movie("ddlj","kj")
obj1.print_info()
print(obj1.__dict__)
print(obj1.__dict__['name'])
print(obj1.moviestyle)
print(round(3.49))