class String:
    def __init__(self):
        self.str1=""
    def get_string(self):
        self.str1=input("Enter The String:")
    def print_string(self):
        print("String:",self.str1.upper())

str1=String()
str1.get_string()
str1.print_string()