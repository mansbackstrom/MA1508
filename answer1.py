"""
Inlämningsuppgift 1
"""

def helloWorld():
    """
    Print hello world
    """
    print("hello world")
#End of helloWorld()

def Luhn(personummer):
    """
    Denna funktioner räknar ut om ett personnummer är godkänt eller inte igenom Luhn-algoritmen
    """
    ursprungligt_nummer = personummer
    personummer = list(personummer)

    index = 0
    # Ta bort allt förutom siffror
    while index < len(personummer):
        if personummer[index] not in "0123456789":
            personummer.pop(index)
        index = index + 1

    index = 0
    total = 0
    # Luhn-algoritm utförs
    while index < len(personummer):
        if index % 2 == 0:
            personummer[index] = int(personummer[index]) * 2
            if int(personummer[index]) > 9:
                personummer[index] = int(personummer[index]) - 9
        total = total + int(personummer[index])
        index = index + 1

    print(f"Total: {total}")
    svar = "godkänt"
    if total % 10 != 0:
        svar = "icke " + svar
    # Luhn-algoritm avslutas
    print(f"Ditt personnummer: {ursprungligt_nummer} är {svar} ")
#End of Luhn