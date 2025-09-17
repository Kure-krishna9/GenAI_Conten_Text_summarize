import validators,streamlit as st
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import YoutubeLoader,UnstructuredURLLoader
import os
## Streamlit app
st.set_page_config(page_title="Langchain : summarize text from youtube or Website")
st.title("Langchain :Summarize Text from youtube or Website")
st.subheader("Summarize URL")
# api_key=os.getenv("Groq_key")
##Get the groq key and url (YT or Website )to be summarized.
with st.sidebar:
    groq_api_key=st.text_input("Groq api key ",value="",type="password")
    
if groq_api_key:
    llm=ChatGroq(groq_api_key=groq_api_key,model="llama-3.1-8b-instant")

genric_url=st.text_input("URL",label_visibility="collapsed")

# groq_api_key = st.text_input("Groq api key", value="", type="password")
# llm = ChatGroq(groq_api_key=groq_api_key, model="llama-3.1-8b-instant")


prompt_template="""Provide a summary of the following context in 300 words: content:{text}"""
prompt=PromptTemplate(template=prompt_template,input_variables=["text"])

if st.button("Summarize the content from YT or Website"):
    ## Validate the all inpute
    if not groq_api_key.strip() or not genric_url.strip():
        st.error("Please provide the information to get started")
    elif not validators.url(genric_url):
        st.error("Please enter a valid Url it can be a YT video url or Website Url")

    else:
        try:
            with st.spinner("waitting...."):
                ### Loading the web or youtube data
                # if "youtube.com" in genric_url:
                #     loader = YoutubeLoader.from_youtube_url(genric_url,
                #         add_video_info=False # 👈 disables title fetch (avoids yt.title error)

                #     )
                #     # docs = loader.load()
                #     # loader=YoutubeLoader.from_youtube_url(genric_url,add_video_info=True)
                # else:
                #     loader = UnstructuredURLLoader(
                #             urls=[genric_url],
                #             ssl_verify=True,
                #             headers={
                #                 "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
                #             },
                #         )
                # docs= loader.load()
                
                if "youtube.com" in genric_url or "youtu.be" in genric_url:
                    loader = YoutubeLoader.from_youtube_url(
                        genric_url,
                        add_video_info=False  # 👈 avoids title fetch issues from YouTube
                    )
                else:
                    loader = UnstructuredURLLoader(
                        urls=[genric_url],
                        ssl_verify=True,
                        headers={
                            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
                        }
                    )

                docs = loader.load()

                ### chain for summarization
                chain=load_summarize_chain(llm, chain_type='stuff',prompt=prompt)
                # summary=chain.run(docs)
                summary = chain.invoke(docs)


                st.success(summary)

        except Exception as e:
            st.error("An error occurred while summarizing.")
            st.exception(e)
