import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

# Load all environment variables from the .env file
load_dotenv()
with st.form("My_form"):

    name=st.text_input("Enter your name")
    age=st.text_input("Enter your age")
    weight=st.text_input("Enter your weight")
    height=st.text_input("Enter your Height")
    submitted=st.form_submit_button("Submit")
api_key = os.environ.get("Google_api_key")
os.environ["GOOGLE_API_KEY"]=api_key
model=ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    tempurature=0.4
)


prompt = PromptTemplate(
    input_variables=["name", "age", "weight", "Height"],
    template="""
You are a helpful health assistant.

Your task is to analyze the user's age and weight and provide a general health assessment. Based on the given information, determine whether the user appears to be underweight, overweight, or within a healthy range.

Then provide:
1. A brief explanation of the assessment.
2. Recommended exercises.
3. A suggested diet plan.
4. General health tips.

User Details:
- Name: {name}
- Age: {age}
- Weight: {weight} kg
- Height: {height} ft

Output Format:

Hi {name},

Based on your age ({age} years) and weight ({weight} kg), and height ({height} ft), you are [Underweight / Healthy Weight / Overweight].

Reason:
[Brief explanation]

Recommended Exercises:
- Exercise 1
- Exercise 2
- Exercise 3

Suggested Diet Plan:
- Breakfast:
- Lunch:
- Dinner:
- Healthy Snacks:

Health Tips:
- Tip 1
- Tip 2
- Tip 3

Note: This is a general recommendation and should not replace professional medical advice.
"""
)

p=prompt.format(name={name},age={age},weight={weight}, height={height})
if submitted:
    st.write(model.invoke(p).content)
