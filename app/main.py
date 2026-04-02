import streamlit as st
import os
import sys

BASE_DIR=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))

sys.path.append(BASE_DIR)

from core.services import DocumentService

from db.database import init_db

init_db()

service=DocumentService()

st.set_page_config(page_title="DocManager", layout="wide")

st.title(" 📁 Smart PDF Document Manager")

st.divider()

tabs=st.tabs(["Upload","Search & View","Analytics"])

with tabs[0]:
    #logic for uploading pdfs
    st.header("Upload PDF Documents")
    Uploaded_File=st.file_uploader("Choose PDF File", type=["pdf"])
    Tags=st.text_input("Tags(comma seperated)")
    Description=st.text_area("Description")
    Lecture_Date=st.date_input("Lecture Date(optional)",value=None)
    if st.button("Upload"):
        if Uploaded_File:
            service.upload_documents(Uploaded_File,Tags,Description,Lecture_Date)
        else:
            st.error("Please upload the file")
with tabs[1]:
    #logic for searching and viewing pdfs
    pass
with tabs[2]:
    #logic for analytics
    pass