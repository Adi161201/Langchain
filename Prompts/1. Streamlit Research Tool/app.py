from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv()
model = ChatGoogleGenerativeAI(model='gemini-2.5-pro')

st.header("research Tool")

paper_input = st.selectbox("Select Research paper Name" , ["Attention is all you need", "Generative AI for Visualization: State of the Art and Future Directions"])
style_input = st.selectbox("Select Explanation Style",["beginner","Technical","Code-Orinted","Mathematical"])
length_input = st.selectbox("Select explanation length",["Short(1-2 paragraphs)","Medium(3-5 paragraphs)","Long(detailed explanation)"])

template= load_prompt('Prompts\\template.json')

if st.button("Summarize"):
    chain = template | model
    result = chain.invoke(
        {
            'paper_input':paper_input,
            'style_input':style_input,
            'length_input':length_input
        }
    )

    st.write(result.content)

