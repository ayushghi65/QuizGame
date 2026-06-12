class QuizGame:
    def __init__(self):
            self.questions = [
        {
            "question": "What is the capital of Nepal?",
            "options": ["Pokhara", "Kathmandu", "Bhaktapur", "Janakpur"],
            "correct": "Kathmandu"
        },
        {
            "question": "What is 5 * 6?",
            "options": ["25", "30", "35", "40"],
            "correct": "30"
        },
        {
            "question": "Who developed Python?",
            "options": ["Guido van Rossum", "Dennis Ritchie", "Bjarne Stroustrup", "James Gosling"],
            "correct": "Guido van Rossum"
        },
        {
            "question": "What does CPU stand for?",
            "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Update"],
            "correct": "Central Processing Unit"
        },
        {
            "question": "Which is not a data type in Python?",
            "options": ["list", "tuple", "array", "dictionary"],
            "correct": "array"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["Saturn", "Jupiter", "Neptune", "Uranus"],
            "correct": "Jupiter"
        },
        {
            "question": "What year did World War 2 end?",
            "options": ["1943", "1944", "1945", "1946"],
            "correct": "1945"
        },
        {
            "question": "What is the smallest prime number?",
            "options": ["0", "1", "2", "3"],
            "correct": "2"
        },
        {
            "question": "Which country has the most population?",
            "options": ["India", "China", "USA", "Indonesia"],
            "correct": "India"
        },
        {
            "question": "What does HTML stand for?",
            "options": ["Hyper Text Markup Language", "High Tech Modern Language", "Home Tool Markup Language", "Hyperlinks and Text Markup Language"],
            "correct": "Hyper Text Markup Language"
        }
        ]
    def question(self,number):
        print(self.questions[number]["question"])
        print(self.questions[number]["options"])
        ans=input("")
        return self.result(number,ans)

    def result(self,number,ans):
        if ans==self.questions[number]["correct"]:
            return True
        else:
             return False   
    def wrong_answer(self,check):
        print(self.questions[check]["correct"])              
                
quiz=QuizGame()
wrong=[]
score=0
for i in range(10):
    if quiz.question(i) is True:
         score+=1

    else:
         wrong.append(i)
print("Your final score is "+str(score)+"/10")
print("The wrong answer are of question number: ")
for i in wrong:
     print(i+1," ",end="")
print("\n")
print("The right answer for wrong ones are:")
for i in wrong:
     print(str(i+1)+"."+" ")
     quiz.wrong_answer(i)

         
