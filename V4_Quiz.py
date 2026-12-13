'''This is my version 4 final. This version is different from version 3 because I have implemented a new feature which
is turning the entire quiz into a more unique good appearance which is in a small new window
using easygui, and this makes it easier much better looking quiz. I have made a new feature where i
can display the quiz summary and the time taken for the quiz. So, this my final version. '''

#Importing modules
import sys
import time
from easygui import *
#Importing the Dictionaries for the quiz questions from another file
from Quiz_dictionaries import *
#Variables
score = 0

start = time.time() #starting time
name_count = 0
AGE = range(10, 101)  #Constant
quiz_summary = ['This is the summary of your questions:\n']
def quiz(): #wrapping the entire
    global score,name_count,AGE,quiz_summary, name,q_category, topic_options
    #Welcome user
    msgbox('\n---------------Welcome to the Quiz-------------')

    #Asking user if they want to play and checks if user is eligible for quiz
    def play_eligible():
        play = buttonbox('Do you want to play? (yes or no): ', choices = ['yes','no']) #Gives user the option between yes or no with buttons
        if play == "yes":
            global AGE
            while True:
                try:
                    age = int(enterbox("please enter the details below to see if your eligible\n Enter your age:")) #give user a window with an enterbox to enter their input
                except ValueError:
                    msgbox("Please enter a valid number or input")
                    continue
                if age in AGE: #A condition to see if user is in the constant variable amount 
                    msgbox('You are eligble for the quiz')
                    break
                elif age < 0:
                    msgbox("Age cannot be a negative number or a unreal number")
                elif age > 110:
                    msgbox('Age cannot be unreal, please enter a valid number')
                else:
                    msgbox("sorry you are not eligible for this quiz\nyou must be between 10 and 100 years old. Quiz exited")
                    sys.exit() #Program is exited
        else:
            msgbox("Ok thanks quiz exited, maybe next time")
            sys.exit()


    play_eligible() #running the play function


    #collects the users name
    while True: #this is not part of the details function so when I want to personalise the quiz I can use the variable name throughtout
        name = enterbox('Enter your name: ')
        if name.isalpha():#to see if input is alphabetical
            break
        elif name is None or name == "":
            name = enterbox('Enter valid name or leave blank agian to use defult name')
            if name is None or name.strip() == "":
                name = "Unidentified"
                msgbox(f'name is {name}')
                break
        else:
            msgbox('please enter only letters')

    #Gives user instructions to the quiz        
    msgbox('-----------------------------------\nInstructions:\n'
           'Your time will also be displayed\n'
           '-Each point you get is 1 point added to the score\n'
           '-First you will pick the level you want the quiz to be\n'
           ' -easy is a 5 questions\n -medium is a 7 question quiz\n -Hard is a 9 question quiz'
           '\n-Then you will pick which category you want your quiz in\n'
           '-Then pick which topic quiz you want in that category\n'
           'At the end your score,details, and question summary will be saved and displayed'
           'Lastly program will give you your question summary if you want')

    #Level of difficulty
    def level():
        global questions_amount, name
        level = buttonbox(f"Hello {name} what level of difficulty do you want?", choices = ['easy','medium','hard'])
        if level == 'easy':
            questions_amount = 5
        elif level == 'medium':
            questions_amount = 7
        else:
            questions_amount = 9 
        msgbox(f'Your quiz will be {questions_amount} questions long')
        
    level()#running the level function

    #Choosing which category user wants their quiz to be in 
    q_category = buttonbox("which category do you want your quiz to be in?\n", choices = ['Sports', 'Education', 'Entertainment'])
    if q_category == 'Sports':
        topic_options = ['General sports','Sports players','Sports dates','Olympics']
    elif q_category == 'Education':
        topic_options = ['Science', 'History', 'Math', 'English', 'DIT']
    elif q_category == 'Entertainment':
        topic_options = ['Songs','Games','Festivals','Movies']
    else:
        msgbox('sorry that is not an option')
        
    #Asks the user which quiz they want to play and ask the questions       
    def  main_routine(): #This is the main routine for the questions of the quiz which the user picks from the categories
        global score, topic_options, q_category, questions_amount,topic, total_questions,name, quiz_summary, quiz_topic
        quiz_topic = buttonbox(f'In {q_category} category, click the quiz topic you want to play\n', choices = topic_options)

        if q_category == 'Sports': #checks which category the user chose
            if quiz_topic == 'General sports': # Checks which option the user clicked
                topic = q_sports_general #assinging the quiz dictionary the user chose with the button clicked, to the variable topic
            elif quiz_topic == 'Sports players':
                topic = q_sports_player
            elif quiz_topic == 'Sports dates':
                topic = q_sports_dates
            else:
                topic = q_olympics

        elif q_category == 'Education': #Education
            if quiz_topic == 'Science': 
                topic = q_education_Science
            elif quiz_topic == 'History':
                topic = q_education_History
            elif quiz_topic == 'Math':
                topic = q_education_Math
            elif quiz_topic == 'English':
                topic = q_education_English
            else:
                topic = q_education_DIT
                
        elif q_category == 'Entertainment': # Entertainment
            if quiz_topic == 'Songs': 
                topic = q_entertainment_songs
            elif quiz_topic == 'Games':
                topic = q_entertainment_games
            elif quiz_topic == 'Festivals':
                topic = q_entertainment_festivals
            else:
                topic = q_entertainment_movies

        with open ('V3quiz_results','a') as file:
                    file.write(f'{name}you choose category {q_category} and topic {quiz_topic}\n Quiz summarry:\n')
            
        msgbox(f'----------------Starting Quiz {name}---------------------')
        question_count = 0
        for k,v in topic.items():
            question_count +=1
            if question_count == questions_amount:
                break
            answer = enterbox(f'{k}\n Enter your answer: ')
            if answer == v:#to see if the answer matches v the value in the dictionary which is the answer 
                msgbox('correct')
                score =+ 1
                file.write('')
            else:
                msgbox(f'incorrect the correct answer is {v}')
                open('V3quiz_results','a')
            with open ('V3quiz_results','a') as file:
                file.write(f'{question_count}. Question is {k}, your answer {answer}, correct answer {v}\n')
            quiz_summary.append(f'{question_count} {k}, your answer {answer}, correct answer {v}\n')
    #running main_rountine function
    main_routine()

        
    #The summary deatils of the users score and percentage
    def sum_details():
        global total_questions,name, quiz_topic, q_category
        total_questions = len(topic)
        

        percentage = (100*score)/total_questions #calculation for the percentage correct
        msgbox(f'---------------------------------------\nThanks {name} for playing the quiz\nscore:{score}/{total_questions} - {percentage:.2f}%\n---------------------------------------')

        #writing the details to an external file
        with open ('V3quiz_results','a') as file:
            file.write(f'Username: {name} score: {score}/{total_questions} Percentage: {percentage :.2f}%\n Category: {q_category}topic: {quiz_topic}, ')
        #asking if user wants quiz question summary
        quiz_sum_display = buttonbox(f'{name} do you want your quiz question summary', choices = ['Yes','No'])
        if quiz_sum_display == 'Yes':
                                     msgbox(" ".join(quiz_summary))
        else:
            end = time.time()
            msgbox(f'Ok, you took {timer} seconds to do the quiz')
            msgbox('Thanks for playing hope you had fun!!!')
            sys.exit


    sum_details()#running the sum_details function

#running the entire code
quiz()

#time calcutor
end = time.time() #ending time
timer = round(end - start, 2) #rounds the var timer
msgbox(f' you took {timer} seconds for the quiz')




#Asking user if they want to play again
quiz_repeat = buttonbox("Do you want to play again?", choices = ['y','n'])
if quiz_repeat == 'y':
    quiz() #repeats the entire code
else:
    #End of quiz
    msgbox(f"Thanks for playing {name} hope you had fun!!!")
    sys.exit
    
