'''Introduction of version 3: This is my Version 3 of the quiz. My 3rd version offers more
personalised features in the quiz, better way to handle an error in name, and it also stores
info to another file. It will consist of three option which are easy, medium, and hard
(which means 5,7,9 questions). It will set name as unidentified and store questions to another file to,
so this makes it better from version 2. '''
#Importing modules
import sys
#Importing the Dictionaries for the quiz questions from another file
from Quiz_dictionaries import *
#Variables
score = 0
name_count = 0
AGE = range(10, 101)  #Constant

print('welcome to the quiz')

#Asking user if they want to play 
def play():
    while True:
        play = input('Do you want to play? (yes or no): ').lower()
        if play == "yes":
            print("please enter the details below to see if your eligible")
            break
        elif play == "no":
            print("Ok thanks quiz exited, maybe next time")
            sys.exit()
        else:
            print("Please enter a valid option (yes or no)")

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
eligibility() #running the eligibility function

#collects the users name
while True: #this is not part of the details function so when I want to personalise the quiz I can use the variable name throughtout
    name = input('Enter your name: ')
    if name.isalpha():#to see if input is alphabetical
        print(f'Hello',name)
        break
    elif name is None or name == "":
        name = input('Enter valid name or leave blank agian to use defult name')
        if name is None or name.strip() == "":
            name = "Unidentified"
            print(f'name is {name}')
            break
    else:
        print('please enter only letters')

#Instruction to the quiz
print('-----------------------------------\nInstructions:\n'
       '-Each point you get is 1 point added to the score\n'
       '-First you will pick the level you want the quiz to be\n'
       ' -easy is a 5 questions\n -medium is a 7 question quiz\n -Hard is a 9 question quiz'
       '\n-Then you will pick which category you want your quiz in\n'
       '-Then pick which topic quiz you want in that category\n'
       'At the end your score and details with be saved and displayed')


#Level of difficulty
def level():
    global questions_amount
    while True:
        level = input("what level of difficulty do you want? easy,medium, or hard").lower()
        if level == 'easy':
            questions_amount = 5
            break
        elif level == 'medium':
            questions_amount = 7
            break
        elif level == 'hard':
            questions_amount = 9 
            break
        else:
            print('please enter a valid input')
    print(f'your quiz will be {questions_amount} questions long')
    
level()#running the level function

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
    global score, topic_options, q_category, questions_amount,topic, total_questions
    print(f'which topic quiz do you want to play\nOptions - {topic_options}')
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

    with open ('V3quiz_results','a') as file:
                file.write(f'{name}you choose category {q_category} and topic {quiz_topic}\n Quiz summarry:\n')
        
    print('starting quiz')
    question_count = 0
    for k,v in topic.items():
        print(k)
        question_count +=1
        if question_count == questions_amount:
            break
        answer = input(f'Enter your answer: ')
        if answer == v:#to see if the answer matches v the value in the dictionary which is the answer 
            print('correct')
            score =+ 1
            file.write(f'{question_count}. Question is {k}, you got it correct, answer: {v}\n')
        else:
            print('incorrect')
            open('V3quiz_results','a')
            with open ('V3quiz_results','a') as file:
                file.write(f'{question_count}. Question is {k}, your answer {answer}, correct answer {v}\n')

#running main_rountine function
main_routine()

    
#The summary deatils of the users score and percentage
def sum_details():
    global total_questions
    total_questions = len(topic)
    

    percentage = (100*score)/total_questions #calculation for the percentage correct
    print('-----------------------------------------------------------------------------------')
    print(f'Thanks {name} for playing the quiz\nYou answered {score} correctly out of {total_questions}')
    print(f'{name} score:{score}/{total_questions} - {percentage:.2f}%\nYour details are saved')
    print('-----------------------------------------------------------------------------------')

    #writing the details to an external file
    with open ('V3quiz_results','a') as file:
        file.write(f'Username: {name} score: {score}/{total_questions} Percentage: {percentage :.2f}%\n')

sum_details()#Running the ending function to summarise users score 


