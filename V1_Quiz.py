'''This is my first version of my quiz which uses dictionaries to store the values of questions and its answers.
It consists of the user picking which quiz they want and getting a score out of the questions they answer.'''
#Importing modules
import sys

#Variables
score = 0

#Dictionaries for the quiz questions
q_sports = {'what is the second most popular sport':'cricket',
            'what is the sport played with a shuttlecock':'badminton',
            'which country is hockey orginated in?':'canada',
            }
q_entertainment = {'what movie has earned the most money':'Avatar',
                   'Finish the last word of the TV show Game of ___':'throne',
                   "what is the film star The Rock's real name":'dwayne johnson',
                   }
q_education = {'What is the last name of the first programmer':'lovelace',
               'what wsa the first coding language in the world':'Plankalkul',
               'what is the keyword def in python?':'function',
               }
q_sports_player = {'what is the famous basketball players last name micheal___':'',
                   'who is the football player who says sui':'',
                   'who is the Indian team captain':'',
                   'who is the nz rugby teams captain?':'',}

q_entertainment_songs = {'what is the most played song':'',
                         'what was taylor swifts first song':'',
                         'what was ed sheerens highest listened song?':'',
                         }
q_education_Math = {'what does the b in BEDMAS stand for?':'brackets',
                    'what is 7 x 14 = ':98,
                    'what letter is the axis that is vertical called on a graph':'y',
                    }
print('welcome to the quiz')

#Asking user if they want to play 
def play():
    play = input('Do you want to play? (yes or no): ')
    if play.lower() == "yes":
        print("please enter the details below to see if your eligible")
    else:
        print("Ok thanks quiz exited, maybe next time")
        sys.exit()

#Checks if the user is eligible for the quiz 
def eligibility():#Function to make it efficient
     while True:
        try:
            age = int(input('Enter your age:'))
        except ValueError:
            print("Please enter a valid number or input")
            continue
        if age >= 10: #A condition only if user is above 10 years old
            print('You are eligble for the quiz')
            break
        else:
            print("sorry you are not eligible for this quiz\nyou must be atleast 10. Quiz exited")
            sys.exit() #Program is exited

play()
eligibility()

#collects the users name
while True: #this is not in a function because when I want to personalise the quiz I can use the variable (name) throughtout
    name = input('Enter your name: ')
    if name.isalpha():#to see if input is alphabetical
        print(f'Hello',name)
        break
    elif name is None or name.strip() == "":
        print('please enter a valid input')
    else:
        print('please enter only letters')
        
          
              
#Asks the user which quiz they want to play and ask the questions  
def main_routine():#This is the main routine for the questions of the quiz and which category they go in
    global score, name, category
    print('which quiz do you want to play\nOptions - 1. general sports,2. education,3. entertainment,4.sports players\n 5.education math, 6.Entertainment Songs\nEnter number of the quiz you want')
    while True:
        try:
            quiz_category = int(input('what quiz do you want to play?'))
            break
        except ValueError:
            print("Please remember to enter the number of the quiz's above")
    if quiz_category == 1: #checking the user input 
        category = q_sports  #assigning the quiz the user chose with the input, to the variable category
    elif quiz_category == 2:
        category = q_education
    elif quiz_category == 3:
        category = q_entertainment
    elif quiz_category == 4:
        category = q_sports_player
    elif quiz_category == 5:
        category = q_education_maths
    elif quiz_category == 6:
        category = q_entertainment_songs 
    else:
        print('sorry that is not an option')
    print('starting quiz')
    for k,v in category.items(): #category is the variable which has the quiz the user chose
        print(k) #we used .items to print the questions which is the first part of the dictionary
        answer = input('Enter your answer: ')
        if answer == v: #to see if the answer match v the value in the dictionary
            print('correct')
            score =+ 1 # add 1 to score
        else:
            print('incorrect')

#The summary deatils of the users score and percentage
def quiz_sum():
    total_questions = len(category)
    percentage = (100*score)/total_questions #calculation for the percentage quesitons correct
    print('-----------------------------------------------------------------------------------')
    print(f'Thanks {name} for playing the quiz\nYou answered {score} correctly out of {total_questions}')
    print(f'{name} score:{score}/{total_questions} - {percentage:.2f}%\n')
    
    
            
#running the functions
main_routine()
quiz_sum()
     
