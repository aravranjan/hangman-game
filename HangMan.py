import random #importing a library
easy=["bat","pear","boat","tree"]
medium=["table","laptop","phone","pillow"]
hard=["galaxy","scared","monkey","cricket"]
level=input("Choose the diificulty:")
level=level.lower()
used_letters=[]

x=random.randint(0,3)#choosing random word 

if(level=="easy"):#choosing difficulty
    word=easy[x]
    lives=7
elif(level=="medium"):
    word=medium[x]
    lives=8
else:
    word=hard[x]
    lives=9

length=len(word)#displaying blanks
blank="-"*length
print(blank)
word_list=list(word)#conerting string into a list
blank_list=list(blank)

    
while "-" in blank_list and lives!=0:#end condition for winning the game
    guess=input("Enter your guess:")
    print(word_list)

    
    if guess in used_letters:
        print("You already guessed this letter")
        guess=input("Enter your guess:")
    else:
        used_letters.append(guess)#keeping track of guessed letter

    
    if(guess in word_list):#checking if guess is right
        for q in range(len(word_list)):
            if(word_list[q]==guess):
                blank_list[q]=guess
                if '-' not in blank_list:
                    print("You won")
                    exit()
                print("Lives remaining:",lives)
                
        a=''.join(blank_list)
        print(a)
    else:
            print("try again")
            lives=lives-1#decresing lives
            print("Lives remaining:",lives)



        

    
    
    