# Class creation
class myClass:

    # private variable
    _privateVar = 27

    # private method
    def __privMeth(self):
        print("I'm inside myClass")

    #function to print value of private variable
    def hello(self):
        print("Private variable value",myClass._privateVar)

#Object creation and method call
foo = myClass()
foo.hello()
foo.__privMeth