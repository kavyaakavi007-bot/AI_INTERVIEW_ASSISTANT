import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_INTERVIEW_ASSIST",page_icon="🤖")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by KAVYAA")
with st.sidebar:
    st.title("My Dashboard")
    with st.expander("My Profile"):
        st.write("Name: Kavyaa")
        st.write("Year: 3rd Year")
        st.write("College: Sethu Institute Of Technology")
        st.write("Self Introduction: I am a B.Tech AI & DS student interested in learning new technologies.")
        with st.expander("Project Description"):
            st.write("AI Interview Assistant")
            st.write("This application generates interview questions based on job role and difficulty using AI.")
role=st.selectbox("Job role",
                  ["Python developer","Java Developer","Data Analyst","Full Stack Developer"])
difficulty = st.selectbox("Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)
model = st.radio( "Choose AI Model",
    ["openai/gpt-oss-120b","openai/gpt-oss-20b","qwen/qwen3.8-27b"]
)
key=st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt = f"Generate 5 interview questions for the role of {role} at {difficulty} difficulty level."
if st.button("Generate response"):
  with st.spinner("Generating questions..."):
      response=client.chat.completions.create(
      model=model,
      messages=[ {"role":"system","content":"You are a 10 years experienced Technical interviewer"},
{"role":"user","content":prompt}],
temperature=0.7
)
      output=response.choices[0].message.content
      st.write(output)
      
