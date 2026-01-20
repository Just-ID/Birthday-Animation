print("God help for the course,\npython is biting me")


# A simple representation of the struggle with Python   

class PythonBiteError(Exception):
    """
    A custom exception to represent the feeling of
    being bittenby python code.
    """
    pass
   
def attempt_a_difficult_task():
    """
    Simulates a frustrating coding session.
    """
    print("Trying to solve a tricky problem...")
    try:
       #the is where the frustrating code would go
         raise PythonBiteError("SyntaxError:IndentationError: unexpected indent")
    except PythonBiteError as e:
        print("omo, python is biting me again!The error is:{e}")
        print("Time to take break and debug later.😓")

        #now lets's run the simulation
        if __name__ == "__main__":
            attempt_a_difficult_task()

        print("God help for this Course,|npython is biting me")


        # A simple representation of the struggle with Python

        class PythonBiteError(Exception):
            """
            A custom exception to represent the feeling of
            being bitten by python code.
            """
            pass
        
def attempt_a_difficult_task():
    """
    simulates a frustrating coding session.
    """
    print("Trying to solve a tricky problem...")
    try:
        #This is where the frustrating code will go
        raise PythonBiteError("syntaxError:IndentationError: unexpected indent")
    except PythonBiteError as e:
        print("omo, Python is biting me again! The error is :{e}")
        print("Time to break and debug later.😓")
    
#Now let's run the simulation
if __name__ == "__main__":
    attempt_a_difficult_task()
            