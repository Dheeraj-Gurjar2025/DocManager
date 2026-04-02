from db.database import get_connection

class DocumentRepository:

    def add_document(self,doc):
        conn=get_connection()
        cursor=conn.cursor()
        cursor.execute("""
        INSERT INTO documents(NAME,PATH,THUMBNAIL_PATH ,TAGS,DESCRIPTION,UPLOAD_DATE,LECTURE_DATE,TOTAL_PAGES),VALUES(?,?,?,?,?,?,?,?,?)""",(
        doc[0],
        doc[1],
        doc[2],
        doc[3],
        doc[4],
        doc[5],
        doc[6],
        doc[7]
        ))

        conn.commit()
        conn.close()
