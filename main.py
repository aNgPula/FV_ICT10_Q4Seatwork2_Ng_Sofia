from pyscript import document, display #To get the info from the HTML for it to be displayed there.

class Classmate: 
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject
    #Using the class and self, we access the attributes and methods for the names, sections, and favorite subject.

    def introduce(self):
        return f"Hello! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}"
    #Using the introduce method for the sentence format of the classlist.

ListOfClassmates = [
    Classmate("Aeiou", "Ruby", "Science"),
    Classmate("Audrey", "Topaz", "Social Science"),
    Classmate("Enzo", "Ruby", "Recess"),
    Classmate("Kelsey", "Sapphire", "Music"),
    Classmate("Gabriel", "Ruby", "PE")
    ]
    #Making a list with 5 students already there so when you generate the list, there will be some students already added to the list.
        
def AddClassMate(e): #From the button to add a classmate.
    name = document.getElementById("UserName").value #Getting the name that the user inputted.
    section = document.getElementById("UserSection").value #Getting the section that the user inputted,
    subject = document.getElementById("FavSubject").value #Getting the favorite subject that the user inputted.

    student = Classmate(name, section, subject) #Getting the data from the 3 variables and class.
    ListOfClassmates.append(student) #Adds the data to the list of classmates
    document.getElementById("InfoOutput").innerHTML = "Classmate added!" #Indicates to the user that it was sucessful

def ShowClassList(e):
    OutputAdded = "<br>".join(s.introduce() for s in ListOfClassmates) #Adds the data u inputted to the introduce method and adds it to the list.
    document.getElementById("InfoOutput").innerHTML = OutputAdded #Showcases the list through innerHTML.

