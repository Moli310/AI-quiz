#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import gradio as gr
import random

# ----------------- Questions -----------------
questions = [
    {"q": "What does AI stand for?", "options": ["Artificial Information", "Automated Intelligence", "Artificial Intelligence 🤖", "Automated Interface"], "answer": 2},
    {"q": "Which is an example of AI in everyday life?", "options": ["Using a calculator", "Voice assistants like Siri or Alexa 💭", "Reading a book", "Turning on a light switch"], "answer": 1},
    {"q": "Which language is most commonly used for AI development?", "options": ["Python 🐍", "HTML", "SQL", "CSS"], "answer": 0},
    {"q": "What is the goal of AI?", "options": ["To replace human intelligence", "To enable machines to mimic human-like intelligence 🤖", "To make faster computers", "To store large amounts of data"], "answer": 1},
    {"q": "Which branch of AI teaches computers to learn from data?", "options": ["Deep Learning 🧠", "Machine Learning", "Natural Language Processing", "Robotics 🤖"], "answer": 1},
]

# ----------------- Shuffle questions -----------------
random.shuffle(questions)
total_questions = 5
current_index = 0
score = 0

# ----------------- Quiz logic -----------------
def quiz_app(selected_option, index=0):
    global score
    # Check answer
    if selected_option == questions[index]["options"][questions[index]["answer"]]:
        score += 1
        result = "✅ Correct!"
    else:
        result = f"❌ Wrong! Correct answer: {questions[index]['options'][questions[index]['answer']]}"
    
    # Move to next question
    next_index = index + 1
    if next_index >= total_questions:
        result += f"\n🎉 Quiz Completed! Score: {score}/{total_questions}"
        next_index = 0
        score = 0
    
    next_question = questions[next_index]["q"]
    options = questions[next_index]["options"]
    
    return next_question, options, next_index, result

# ----------------- Gradio Interface -----------------
iface = gr.Interface(
    fn=quiz_app,
    inputs=[
        gr.Radio(choices=questions[0]["options"], label=questions[0]["q"]),
        gr.Number(value=0, visible=False)  # Hidden index tracker
    ],
    outputs=[
        gr.Textbox(label="Next Question"),
        gr.Radio(label="Options"),
        gr.Number(label="Index", visible=False),
        gr.Textbox(label="Result")
    ],
    live=True
)

iface.launch()

