"""
main
"""

import answer1

def main():
    """
    Eternal loop enter q to stop
    """

    stop = False
    
    while not stop:
        print("1) helloWorld")
        print("2) Luhn")
        print("q) quit")
        choice = input(">> ")
        
        if choice == "q":
            print("Bye")
            stop = True

        if choice == "1":
            answer1.helloWorld()
        
        if choice == "2":
            personummer = input("enter personnummer >> ")
            answer1.Luhn(personummer)

if __name__ == "__main__":
    main()
