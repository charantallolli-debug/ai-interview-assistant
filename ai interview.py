import gradio as gr
'''import whisper'''
import random
import google.generativeai as genai

# Configure Gemini API Key
genai.configure(api_key="AIzaSyBi0ixpVTjxTF56doBQnDedlDj4MXHdDMw")

# Load Whisper model
'''whisper_model = whisper.load_model("tiny")'''

# List of AI-generated interview questions
interview_questions = [
    "Tell me about yourself.",
    "Describe a challenge you faced and how you handled it.",
    "What are your strengths and weaknesses?",
    "Why do you want to work at this company?",
    "Where do you see yourself in five years?",
    "Can you describe a time when you worked successfully as part of a team?",
    "How do you handle pressure or stressful situations?",
    "Give an example of when you showed leadership skills.",
    "Tell me about a time you failed. What did you learn from it?",
    "What motivates you to perform well in your work?",
    "How do you prioritize tasks when you have multiple deadlines?",
    "What skills or experiences make you a good fit for this role?",
    "Can you tell me about a project you’re proud of?",
    "How do you stay updated with the latest trends in your field?",
    "Do you prefer working independently or in a team? Why?",
]


def generate_question():
    return random.choice(interview_questions)

def analyze_response_with_gemini(user_text):
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = f"""
    You are an AI interviewer providing brief and constructive feedback to a candidate's answer in a job interview.
    Here is the candidate's answer:
    "{user_text}"
    Provide short feedback (1-2 sentences only).
    """
    response = model.generate_content(prompt)
    return response.text.strip()

def process_input(user_input):
        
    feedback = analyze_response_with_gemini(user_input)
    return user_input, feedback

def start_interview():
    return generate_question(), "", ""  # Reset inputs

with gr.Blocks() as app:
    gr.Markdown("# AI Interview Chatbot (Text) - Powered by Gemini Flash")
    
    ai_question = gr.Textbox(label="AI-Generated Question", interactive=False)
    user_input = gr.Textbox(label="Your Answer")
    feedback_output = gr.Textbox(label="AI Feedback", interactive=False)
    
    submit_btn = gr.Button("Submit")
    clear_btn = gr.Button("New Question")
    
    submit_btn.click(process_input, inputs=[user_input], outputs=[user_input, feedback_output])
    clear_btn.click(start_interview, inputs=[], outputs=[ai_question, user_input, feedback_output])
    
    app.load(start_interview, inputs=[], outputs=[ai_question, user_input, feedback_output])
    
app.queue()
app.launch()