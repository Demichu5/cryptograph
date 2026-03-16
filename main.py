from datetime import datetime
from typing import Union

def getCrypt():
    date = datetime.now()

    dateDay = date.day
    dateMonth = date.month
    dateTime = date.strftime("%H")

    return int(dateDay * dateMonth * int(dateTime))

def hash(text, key):
    arrayText = []
    for letter in text:
        crypt = ((ord(letter) + key) * 7)
        arrayText.append(crypt)

    return arrayText

def unHash(text, key):
    arrayText = []
    for letter in text:
        unCrypt = int((letter / 7) - key)
        arrayText.append(chr(unCrypt))

    string = ''.join(arrayText)
    return string

text1 = hash("Hello World!", getCrypt())
text2 = unHash(text1, getCrypt())

print(f"Text0: Hello World!\nText1: {text1}\nText2: {text2}")

print(unHash(hash("Działa?!", getCrypt()), getCrypt()))
