import random

print("Welcome to the Quiz challenge !!!")

name = input(int("Name:"))
print("Welcome",name)

mood = input(int("If you want to play easy mood, Click A:"))
mood = input(int("If you want to play hard mood, Click B:"))

if mood == "B" :

    print("\n Q1.WHAT IS A NAME OF RUSSIA'S CAPITAL ?" \
    "a. moscow" \
    "b. delhi" \
    "c. manila" \
    "d. tokyo")

    Answer = input(int("Answer :")).lower()
    
    if Answer == "a" :
        print("Right")
    else :
        print("Wrong")

    print("\n Q2.WHICH IS THE DEEPEST OCEAN TRENCH IN THE WORLD ?" \
    "a. JAVA TRENCH" \
    "b. TONGA TRENCH" \
    "c. MARIANA TRENCH" \
    "d. PUETRO RICO TRENCH")

    Answer = input(int("Answer :")).lower()
    
    if Answer == "c":
            print("Right")
    else :
            print("Wrong")

    print("\n Q3.Which country is the only one that borders both the Caspian Sea and the Persian Gulf?" \
    "a. Iran" \
    "b. Usa" \
    "c. Canada" \
    "d. India")

    Answer = input(int("Answer")).lower()


    if Answer == "c":
         print("Right")
    else :
        print("Wrong")

elif mood == "A" :
    print("\n Q1.What is sum of first 10 numbers ?" \
     "a. 56" \
     "b. 45" \
     "c. 55" \
     "d. 75")

    Answer = input(int("Answer :")).lower()

    if Answer == "c" :
         print("Right")
    else :
         print("Wrong")

    print(("\n Q2.What is the capital of India?"
    "a. Mumbai"
    "b. Chennai"
    "c. Ahmadabad"
    "d. Delhi"))

    Answer = input(int("Answer : "))

    if Answer == "d" :
         print("Right")
    else :
         print("wrong")


    print("\n Q3.How many days are there in a week?" \
    "a. 5" \
    "b. 6" \
    "c. 7" \
    "d. 8")

    Answer = input(int("Answer :"))

    if Answer == "c" :
         print("Right")
    else :
         print("Wrong")

else :

     print("Invalide mood !!! select again please ... ")

     