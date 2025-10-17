"""
Inlämningsuppgift 1
"""

import math
import heapq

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

def entroponin (probabilities):
    """
    H = - ( Pi*log(Pi) )
    """
    bits = 0
    for element in probabilities:
        bits = bits + element * math.log2(element)
    bits = -bits
    print("entroponin: ",round(bits, 2))

def huffman(probabilities):
    """
    Räknar ut kodorden och genomsnittslängden för huffmankoden.
    """
    heap = [[p, [str(i), ""]] for i, p in enumerate(probabilities)]
    heapq.heapify(heap)

    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)

        for pair in lo[1:]:
            pair[1] = '0' + pair[1]
        for pair in hi[1:]:
            pair[1] = '1' + pair[1]
        heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])

    huff = sorted(heapq.heappop(heap)[1:], key=lambda p: int(p[0]))
    codes = [code for (_, code) in huff]
    L = sum(probabilities[i] * len(codes[i]) for i in range(len(probabilities)))

    print("kodorden: ", codes, "\ngenomsnittslängden: ", L)

def inlamning2 (userEntry):
    """
    Inlämningsuppgift 2 uppgift 1.
    """
    list1 = []
    previousElement = ""
    for element in userEntry:
        if element in "0123456789":
            if element == "0":
                previousElement = element
            if element != "0":
                previousElement += '.' + element
                list1.append(float(previousElement))
    if sum(list1) != 1:
        raise ValueError("The numbers must sum to 1")
    entroponin(list1)
    huffman(list1)
