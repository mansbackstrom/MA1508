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
        print("3) inlämning 2")
        print("q) quit")
        choice = input(">> \n")
        
        if choice == "q":
            print("Bye")
            stop = True

        if choice == "1":
            answer1.helloWorld()
        
        if choice == "2":
            personummer = input("enter personnummer >> ")
            answer1.Luhn(personummer)
        
        if choice == "3":
            userEntry = input("Enter a list of numbers that will add up to 1 example 0.5 0.5 = 1\n>> ")
            try:
                answer1.inlamning2(userEntry)
            except ValueError as e:
                print("Invalid input, please try again.")
                print("Error details:", e, "\n")

if __name__ == "__main__":
    main()
