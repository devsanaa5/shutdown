# Dhriti is facing difficulty while switching off the system
# . So, he designs a program that will check few conditions before shutting down a program.
# Create a function called shutdown.
#  Place few conditions in the function. If the input by the user is "Yes" then it will display
#  shutting down. And if the user enters no, 
# then it will display abort shut down.
#  If some other input is passed, then it is going to display "sorry."

def shutdown():
    system = input("enter by the user: ")

    if system == "yes":
        print("shutting down")
    elif system == "no":
        print("abort shut down")
    else:
        print("sorry")
