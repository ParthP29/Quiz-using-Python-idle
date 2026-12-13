'''This is my Second version of my quiz My version 2 offers more variation of options of quizzes and lets the user
keep track of their score. My version 2 is different from my version 1 because I have added new features which are
firstly the user picks which category quiz, they want to play (sports, education, entertainment). Then once they choose
the category there are more options of quizzes in that genre. The next new feature is that I have made an option to
display a live scoring system with each question. Another factor that is different is that I have made a new file for my
dictionaries which contains questions and answer and options (I’ll import them). This makes it better from the previous
one because it makes sure the user is not limited with choices. '''

#Importing modules
import sys

#Setting Variables
score = 0
opt_count = 0
AGE = range(10,101)

#Importing the Dictionaries for the quiz questions from another file

from Quiz_dictionaries import *
                         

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
    global AGE
    while True:
        try:
            age = int(input('Enter your age:'))
        except ValueError:
            print("Please enter a valid number or input")
            continue
        if age in AGE: #A condition to see if user is in the constant variable amount 
            print('You are eligble for the quiz')
            break
        elif age < 0:
            print("Age cannot be a negative number or a unreal number")
        elif age > 110:
            print('Age cannot be unreal, please enter a valid number')
        else:
            print("sorry you are not eligible for this quiz\nyou must be between 10 and 100 years old. Quiz exited")
            sys.exit() #Program is exited   
            
play() #running the play function
eligibility() #running the details function

#collects the users name
while True: #this is not part of the details function so when I want to personalise the quiz I can use the variable name throughtout
    name = input('Enter your name: ')
    if name.isalpha():#to see if input is alphabetical
        print(f'Hello',name)
        break
    elif name is None or name.strip() == "":
        print('please enter a valid input')
    else:
        print('please enter only letters')




#Assigning the variable option to the correct options for the question the user gets asked if 


#Choosing which category user wants their quiz to be in 
print('which category do you want your quiz to be in?\nOptions - 1. Sports, 2. Education, 3. Entertainment')
while True:
    try:
        q_category = int(input('Enter category number here: '))
    except ValueError:
        print('PLease remember to enter the number of the categories above')
        continue
    if q_category == 1:
        topic_options = '1.General sports, 2.Sports players, 3. Sports dates, 4.Olympics'
        break
    elif q_category == 2:
        topic_options = '1.Science, 2.History, 3.Math, 4.English, 5.DIT,'
        break
    elif q_category == 3:
        topic_options = '1.Songs, 2.Games, 3.Festivals, 4.movies'
        break
    else:
        print('sorry that is not an option')




    
#Asks the user which quiz they want to play and ask the questions       
def  main_routine(): #This is the main routine for the questions of the quiz which the user picks from the categories
    global score, name, category, topic_options, q_category,topic
    print(f'In your chosen category, which topic quiz do you want to play\nOptions - {topic_options}')
    while True:
        try:
            quiz_topic = int(input('what quiz do you want to play?'))
        except ValueError:
            print("Please remember to enter the number of the quiz's above")
            continue
        if q_category == 1: #checks which category the user chose so it only assigns the dictionary which in that category
            if quiz_topic == 1: # Checks the user input
                topic = q_sports_general #assinging the quiz the user chose with the input, to variable topic
                break
            elif quiz_topic == 2:
                topic = q_sports_player
                break
            elif quiz_topic == 3:
                topic = q_sports_dates
                break
            elif quiz_topic == 4:
                topic = q_olympics
                break
            else:
                print('sorry that is not an option')

        elif q_category == 2: #Education
            if quiz_topic == 1: 
                topic = q_education_Science
                break
            elif quiz_topic == 2:
                topic = q_education_History
                break
            elif quiz_topic == 3:
                topic = q_education_Math
                break
            elif quiz_topic == 4:
                topic = q_education_English
                break
            elif quiz_topic == 5:
                topic = q_education_DIT
                break
            else:
                print('sorry that is not an option')
                
        elif q_category == 3: # Entertainment
            if quiz_topic == 1: 
                topic = q_entertainment_songs
                break
            elif quiz_topic == 2:
                topic = q_entertainment_games
                break
            elif quiz_topic == 3:
                topic = q_entertainment_festivals
                break
            elif quiz_topic == 4:
                topic = q_entertainment_movies
                break
            else:
                print('sorry that is not an option')

#Assigning the variable option to the correct options for the question the user gets asked

            
    print('starting quiz')
    for k,v in topic.items():
        print(k, score)
        answer = input('Enter your answer: ')
        if answer == v:#to see if the answer matches v the value in the dictionary which is the answer 
            print('correct')
            score =+ 1
        else:
            print('incorrect')

#The summary deatils of the users score and percentage
def quiz_sum():
    total_questions = len(topic)
    percentage = (100*score)/total_questions #calculation for the percentage correct
    print('-----------------------------------------------------------------------------------')
    print(f'Thanks {name} for playing the quiz\nYou answered {score} correctly out of {total_questions}')
    print(f'{name} score:{score}/{total_questions} - {percentage:.2f}%\n')
    print('-----------------------------------------------------------------------------------')
    
            
#running the rest of the functions
main_routine()
quiz_sum()
     
