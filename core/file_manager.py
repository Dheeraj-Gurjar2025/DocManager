
from datetime import datetime
import os

PDF_STORAGE=os.path.join("storage","pdfs")

class FileManager:
 
    def save_file(self,Uploaded_File):
        # Generating unique name
        timestamp=datetime.now().strftime("%Y%m%d%H%M%S")
        filename=f"{timestamp}_{Uploaded_File.name}"
        file_path=os.path.join(PDF_STORAGE,filename)
        #Saving the file
        with open(file_path,"wb") as f:
            f.write(Uploaded_File.read())
        print("File uploaded successfuly")
        return file_path