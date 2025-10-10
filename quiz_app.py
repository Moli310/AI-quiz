#!/usr/bin/env python
# coding: utf-8

# In[1]:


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

# Shuffle questions
random.shuffle(questions)
total_questions = len(questions)

# ----------------- Quiz State -----------------
quiz_state = {
    "index": 0,
    "score": 0
}

# ----------------- Quiz Logic -----------------
def next_question(selected_option=None):
    index = quiz_state["index"]
    score = quiz_state["score"]
    
    result_text = ""
    # Check previous answer
    if selected_option is not None:
        correct_option = questions[index]["options"][questions[index]["answer"]]
        if selected_option == correct_option:
            score += 1
            result_text = "✅ Correct!"
        else:
            result_text = f"❌ Wrong! Correct answer: {correct_option}"
        quiz_state["score"] = score
    
    # Move to next question
    index += 1
    if index >= total_questions:
        final_score = quiz_state["score"]
        quiz_state["index"] = 0
        quiz_state["score"] = 0
        return "", [], 0, f"🎉 Quiz Completed! Your Score: {final_score}/{total_questions}\nClick Next to play again!"
    
    quiz_state["index"] = index
    current_question = questions[index]["q"]
    options = questions[index]["options"]
    question_number = f"Question {index + 1}/{total_questions}"
    
    return current_question, options, index, result_text or question_number

# ----------------- Gradio Interface -----------------
with gr.Blocks() as demo:
    question_text = gr.Textbox(label="Question", interactive=False)
    options = gr.Radio(label="Options", choices=questions[0]["options"])
    index_tracker = gr.Number(value=0, visible=False)
    result_box = gr.Textbox(label="Result / Info", interactive=False)
    
    next_button = gr.Button("Next Question")
    
    next_button.click(
        fn=next_question,
        inputs=[options],
        outputs=[question_text, options, index_tracker, result_box]
    )

demo.launch()


# In[ ]:




