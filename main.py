from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import streamlit as st
load_dotenv()

model=ChatGroq(model="llama-3.1-8b-instant",api_key=st.secrets["GROQ_API_KEY"])
parser=StrOutputParser()
st.title("FRENCH LANGUAGE ASSISTANT🤖")
query=st.text_input("Enter Topic:")

if st.button("General Answer"): 
    if query=="":
        st.warning("Enter Your Question")
    else:
# topic=input("enter topic:")
        p1_prompt= PromptTemplate(template= """explain the topic in detail {topic}""", input_variables=["topic"])
        p1_chain=p1_prompt|model|parser
        detailed_notes=p1_chain.invoke({"topic":query})

        p2_prompt=PromptTemplate(template="""generate 10 important question realted to this topic: {topic}""",input_variables=["topic"])
        p2_chain=p2_prompt|model|parser
        question=p2_chain.invoke({"topic":query})

        p3_prompt=PromptTemplate(template= """You are AI Assistant. Combine the notes and questions. detailed_notes:{notes} ,questions: {questions}""",input_variables=["notes","questions"])
        p3_chain=p3_prompt|model|parser

        final_result=p3_chain.invoke({"notes":detailed_notes,"questions":question})
        st.subheader("AI Response")
        st.write(final_result)
        st.divider()
        st.success("Successfully Generated Answer✅")
