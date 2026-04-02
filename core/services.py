from db.repository import DocumentRepository
from core.file_manager import FileManager
from core.thumbnail import ThumbnailGenerator
from datetime import datetime
import os


class DocumentService:
    def __init__(self):
        self.repo=DocumentRepository()
        self.file_manager=FileManager()
        self.thumbnail=ThumbnailGenerator()
    
    def upload_documents(self,Uploaded_File,Tags,Description,Lecture_Date=None):
        #doc=[]
          # save the file - {timestamp}_test.pdf
        file_path=self.file_manager.save_file(Uploaded_File)
          # Generate thumbnails
        thumb_path=self.thumbnail.generate_thumbnail(file_path)
          # find total no of pages
        total_pages = self.thumbnail.get_total_pages(file_path)
          # convert the document pages to images like 1.jpeg,2.jpeg
          # create required variable like Lecture_date
          # store to db
        #self.repo.add_document(doc)
          