import streamlit as st
from vectorstore import VectorStore
from chatbot import Chatbot


def main():
    st.title("Document the bot")
    st.write("ask question from the document")
    
    #initilization sesion state 
    if "chat_history" not in st.session_state:
        st.session_state.chat_history=[]
        
    with st.sidebar:
        st.header("API Key")  
        cohere_api_key=st.text_input("Cohere API Key",type="password")
        pinecone_api_key=st.text_input("Pinecone API Key",type="password")
        
        
    #uload the doc
    uploaded_file=st.file_uploader("upload the file",type="pdf")
    user_query=st.text_input("Ask a question based on doc")
    
    #process after submitting the document
    if st.button("Submit") and uploaded_file and cohere_api_key and pinecone_api_key:
        with st.spinner("Processsing PDF.."):
            with open("uploaded_doc.pdf","wb") as f:
                f.write(uploaded_file.read())
                
                vectorstore   = VectorStore("uploaded_doc.pdf",cohere_api_key,pinecone_api_key)
                chatbot = Chatbot(vectorstore,cohere_api_key)
                with st.sinner("Answering your query..."):
                    response, retrieved_info = chatbot.respond(user_query)
                    st.session_start["chat_history"].append((user_query,response,retrieved_info))
                    
    #dislay the result
    if st.session_state["chat_history"]:
        for user_query, response, retrieved_info in st.session_state["chat_history"]:
            st.write(f"**You:**{user_query}")
            
            
            accumulated_info=""
            for event in response:
                if event.event_type=="text-generation":
                    accumulated_info += event.text
            st.write(f"**Bot:**{accumulated_info}")
            
    if __name__=="__main__":
        main()  
                   