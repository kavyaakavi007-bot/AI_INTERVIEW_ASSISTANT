import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_INTERVIEW_ASSIST")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by KAVYAA")
role=st.selectbox("Job role",
                  ["Python developer","Java Developer","Data Analyst","Full Stack Developer"])
key=st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt="Generate 5 interview Questions for the role of"+role
if st.button("Generate response"):
      response=client.chat.completions.create(
      model="openai/gpt-oss-120b",
      messages=[ {"role":"system","content":"You are a 10 years experienced Technical interview"},
{"role":"user","content":prompt}],
temperature=0.7
)
      output=response.choices[0].message.content
      st.write(output)
      
