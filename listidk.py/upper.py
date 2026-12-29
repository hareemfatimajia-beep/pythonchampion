class upper:

    def __init__(self):
        self.str = ""

    def get_String(self):
        self.str = input("Enter string :")

    def print_string(self):
        print("Results",self.str.upper())

r = upper()
r.get_String()
r.print_string()