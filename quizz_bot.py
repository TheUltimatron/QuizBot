from fileinput import filename

import telebot
from telebot import types
import json

questions_file = 'quiz_questions.json'
#Where I can find the quiz_questions.json file? I want to create it myself and add questions and answers to it.
#You can create the `quiz_questions.json` file in the same directory as your Python script. Here's an example of how the JSON file might look:
#Ok thanks! I will create the file and add questions to it.

TOKEN = '8475170919:AAFs-EVb5AvXXhqL1hj-oIQAHvyvwbcT8aw'
bot = telebot.TeleBot(TOKEN)
user_scores = {}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton("Начать викторину")
    item2 = types.KeyboardButton("Мой счет")
    markup.add(item1, item2)
    bot.send_message(message.chat.id, "Привет! Я - викторинатор. Выберите действие:", reply_markup=markup)
@bot.message_handler(func=lambda message: True)

#How can I add json file to save quiz questions and answers? I want to be able to edit the quiz without changing the code.
#You can use the `json` module in Python to read and write quiz questions and answers from a JSON file. Here's an example of how you can implement this:
def load_quiz(questions_file):
    with open(questions_file, 'r') as file:
        quiz = json.load(file)
    return quiz

def handle_message(message):
    if message.text == "Начать викторину":
        quiz = load_quiz(questions_file)
        score = 0
        for question in quiz:
            bot.send_message(message.chat.id, question['question'])
            # Here you would need to implement a way to receive the user's answer and check it against the correct answer in the quiz data.
            # This is a simplified example and does not include the logic for handling user responses.
        user_scores[message.chat.id] = score
    elif message.text == "Мой счет":
        score = user_scores.get(message.chat.id, 0)
        bot.send_message(message.chat.id, f"Ваш счет: {score}")
    else:
        bot.send_message(message.chat.id, "Пожалуйста, выберите действие из меню.")
bot.polling()
