from components import Components

myapp = Components()

def app():

    #app title
    myapp.title()

    #app sidebar
    myapp.sidebar()

    #number inputs
    num1 = myapp.number("Enter first number", min_value=0, max_value=100000000, step=1)
    num2 = myapp.number("Enter second number", min_value=0, max_value=100000000, step=1)

    #number calculation
    myapp.calculate(num1, num2)

if __name__ == "__main__":
    app()

