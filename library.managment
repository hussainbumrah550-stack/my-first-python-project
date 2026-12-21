class library:
    def __init__(self,name):
        self.name = name
        self.book = []
        self.no0fbook = 0
    def add_book(self,kitab):
        self.book.append(kitab)
        self.no0fbook +=1
        print(f"{kitab} --> {self.name} me add ho gye")
        
    def show_book(self):
        print(f"\n-----{self.name}-----")
        print(f"total book is : {self.no0fbook}")
        print(f"book : {self.book} ")
        
    def check_book(self):
        if self.no0fbook == len(self.book):
            print("hesab barabar hai")
        else:
            print("hesab me garbar hey")
            
l1 = library("SCHOOL LIBRARY")        
l2 = library("TUTION LIBRARY")        
l3 = library("SHOP LIBRARY") 
    
l1.add_book("GOOGLE")
l1.add_book("INTELIGENT")



l2.add_book("IMPOSSIBLE")       
l2.add_book("DARK JOKES")       
l2.add_book("MEMES")

l3.add_book("CRICKET")       
l3.add_book("F1")       
l3.add_book("TENIS")       
l3.add_book("FOOTBALL") 

l1.show_book()
l1.check_book()

l2.show_book()
l2.check_book()

l3.show_book()
l3.check_book()
