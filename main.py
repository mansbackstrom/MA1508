"""
Inlämningsuppgift 1
"""

def main():
    """
    Eternal loop enter q to stop
    """
    print("enter q to quit")
    stop = False
    choice = input(">> ")
    while not stop:
        if choice == "q":
            print("Bye")
            stop = True

if __name__ == "__main__":
    main()
