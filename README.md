 Quiz Game

## Description
An interactive quiz game built in Python with OOP principles. Test your knowledge with 10 multiple-choice questions across various topics.

## Features
- 10 multiple-choice questions with 4 options each
- Interactive question display with options
- Real-time score tracking
- Shows final score at the end
- Displays which questions were answered incorrectly
- Shows correct answers for wrong questions
- Easy to add more questions
- Error handling for invalid inputs

## How to Use
1. Run the program: `python QuizGame.py`
2. Answer each question by typing the correct answer option
3. Program tracks your score automatically
4. After all 10 questions:
   - See your final score (out of 10)
   - See which question numbers you got wrong
   - See the correct answers for wrong questions

## Example
$ python QuizGame.py
What is the capital of Nepal?

['Pokhara', 'Kathmandu', 'Bhaktapur', 'Janakpur']

Enter answer: Kathmandu
What is 5 * 6?

['25', '30', '35', '40']

Enter answer: 30
... (continue with remaining questions)
Your final score is 8/10

The wrong answer are of question number:

3 5
The right answer for wrong ones are:

3. array

5. Jupiter

## Question Topics
- Geography (Nepal capital)
- Math (arithmetic)
- Programming (Python)
- Technology (CPU, HTML)
- Data types
- Astronomy (planets)
- History (World War 2)
- Math theory (prime numbers)
- Geography (population)
- Technology (HTML)

## Technologies Used
- Python
- Object-Oriented Programming (OOP)
- List and Dictionary data structures
- User input validation

## Class Structure
```python
class QuizGame:
    - __init__(self): Initialize questions
    - question(number): Display question and get answer
    - result(number, answer): Check if answer is correct
    - wrong_answer(number): Show correct answer
```

## File Format
Questions stored in `__init__` as:
```python
{
    "question": "Question text",
    "options": ["option1", "option2", "option3", "option4"],
    "correct": "correct_answer"
}
```

## How to Add More Questions
1. Open QuizGame.py
2. Find the questions list in `__init__`
3. Add new question dictionary:
```python
{
    "question": "Your new question?",
    "options": ["answer1", "answer2", "answer3", "answer4"],
    "correct": "correct_answer"
}
```
4. Update the loop to include new question (change `range(10)` to `range(11)` etc.)

## Author
Your Name

## Date
2026