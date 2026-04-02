
import os
import pymupdf

THUMBNAIL_DIR=os.path.join("storage","thumbnails")


class ThumbnailGenerator:
    def generate_thumbnail(self,pdf_path):
        doc=pymupdf.open(pdf_path)
        page=doc.load_page(0)
        pix=page.get_pixmap()
        base_name=os.path.basename(pdf_path).replace(".pdf",".png")
        print("PDF PATH:", pdf_path)
        thumb_path=os.path.join(THUMBNAIL_DIR,base_name)
        pix.save(thumb_path)
        doc.close()
        return thumb_path
    
    def get_total_pages(self,pdf_path):
        doc=pymupdf.open(pdf_path)
        total_pages=len(doc)
        print("PAGE COUNT:", total_pages)
        doc.close()
        return total_pages