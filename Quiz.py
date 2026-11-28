#****************************** Welcome to the amazing Quiz challange *****************************

print("Welcome to the Quiz challenge !!!")

name = input(str("Name:"))
print("Welcome",name)

mood = input(str("If you want to play easy mood, Click A"
"\notherwise Click B : "))


if mood == "B" :

    print("\n Q1.WHAT IS A NAME OF RUSSIA'S CAPITAL ?" \
    "\na. moscow" \
    "\nb. delhi" \
    "\nc. manila" \
    "\nd. tokyo")

    Answer = input(str("Answer :")).lower()
    
    if Answer == "a" :
        print("Right")
    else :
        print("Wrong")

    print("\n Q2.WHICH IS THE DEEPEST OCEAN TRENCH IN THE WORLD ?" \
    "\na. JAVA TRENCH" \
    "\nb. TONGA TRENCH" \
    "\nc. MARIANA TRENCH" \
    "\nd. PUETRO RICO TRENCH")

    Answer = input(str("Answer :")).lower()
    
    if Answer == "a":
            print("Right")
    else :
            print("Wrong")

    print("\n Q3.Which country is the only one that borders both the Caspian Sea and the Persian Gulf?" \
    "\na. Iran" \
    "\nb. Usa" \
    "\nc. Canada" \
    "\nd. India")

    Answer = input(str("Answer :")).lower()


    if Answer == "c":
         print("Right")
    else :
        print("Wrong")

elif mood == "A" :
    print("\n Q1.What is sum of first 10 numbers ?" \
     "\na. 56" \
     "\nb. 45" \
     "\nc. 55" \
     "\nd. 75")

    Answer = input(str("Answer :")).lower()

    if Answer == "c" :
         print("Right")
    else :
         print("Wrong")

    print(("\n Q2.What is the capital of India?"
    "\na. Mumbai"
    "\nb. Chennai"
    "\nc. Ahmadabad"
    "\nd. Delhi"))

    Answer = input(str("Answer : "))

    if Answer == "d" :
         print("Right")
    else :
         print("wrong")


    print("\n Q3.How many days are there in a week?" \
    "\na. 5" \
    "\nb. 6" \
    "\nc. 7" \
    "\nd. 8")

    Answer = input(str("Answer :"))

    if Answer == "c" :
         print("Right")
    else :
         print("Wrong")

else :

     print("Invalide mood !!! select again please ... ")

