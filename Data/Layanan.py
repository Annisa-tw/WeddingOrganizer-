import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="WO"
)
mycursor = mydb.cursor()

class Layanan:
    def __init__(self, Nama, Harga, Jenis):
        self.Nama = Nama
        self.Harga = Harga
        self.Jenis = Jenis 

    @staticmethod
    def InsertLayanan(Nama, Harga, Jenis):
        sql = "INSERT INTO layanan (Nama, Harga, Jenis) VALUES (%s, %s, %s)"
        val = (Nama, Harga, Jenis)
        mycursor.execute(sql, val)
        mydb.commit()
        return mycursor.lastrowid 

    @staticmethod
    def UpdateLayanan(ID_Layanan, Nama, Jenis, Harga):
        sql = "UPDATE layanan SET Nama=%s, Jenis=%s, Harga=%s WHERE ID_Layanan=%s"
        val = (Nama, Jenis, Harga, ID_Layanan)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def DeleteLayanan(ID_Layanan):
        sql = "DELETE FROM layanan WHERE ID_Layanan=%s"
        val = (ID_Layanan,)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def get_all():
        sql = "SELECT ID_Layanan, Nama, Harga, Jenis FROM layanan"
        mycursor.execute(sql)
        return mycursor.fetchall()
    
    @staticmethod
    def get_by_id(ID_Layanan):
        sql = "SELECT ID_Layanan, Nama, Harga, Jenis FROM layanan WHERE ID_Layanan=%s"
        val = (ID_Layanan,)
        mycursor.execute(sql, val)
        return mycursor.fetchone()
    
    @staticmethod
    def search_by_name(keyword):
        sql = "SELECT ID_Layanan, Nama, Jenis, Harga FROM layanan WHERE Nama LIKE %s"
        val = ("%" + keyword + "%",)
        mycursor.execute(sql, val)
        return mycursor.fetchall()
