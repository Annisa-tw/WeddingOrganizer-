import mysql.connector

from Data.Layanan import Layanan

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="WO"
)
mycursor = mydb.cursor()

class Catering(Layanan):
    def __init__(self, Nama, Harga, Porsi, Jenis_Catering):
        super().__init__(Nama, Harga, "Catering")
        self.Porsi = Porsi
        self.Jenis_Catering = Jenis_Catering

    @staticmethod
    def InsertCatering(Nama, Porsi, Harga, Jenis_Catering):
        ID_Layanan = Layanan.InsertLayanan(Nama, Harga, "Catering")
        sql = "INSERT INTO catering (ID_Layanan, Porsi, Jenis_Catering) VALUES (%s, %s, %s)"
        val = (ID_Layanan, Porsi, Jenis_Catering)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def get_all():
        sql = """
            SELECT c.ID_Catering, l.Nama, l.Harga, c.Porsi, c.Jenis_Catering
            FROM catering c
            JOIN layanan l ON c.ID_Layanan = l.ID_Layanan
        """
        mycursor.execute(sql)
        return mycursor.fetchall()
    
    @staticmethod
    def get_by_id(ID_Catering):
        cursor = mydb.cursor()
        query = """
            SELECT c.ID_Catering, l.Nama, l.Harga, c.Porsi, c.Jenis_Catering
            FROM catering c
            JOIN layanan l ON c.ID_Layanan = l.ID_Layanan
            WHERE c.ID_Catering = %s
        """
        cursor.execute(query, (ID_Catering,))
        return cursor.fetchone()

    @staticmethod
    def UpdateCatering(ID_Catering, Nama, Porsi, Harga, Jenis_Catering):
        sql_c = "UPDATE catering SET Porsi=%s, Jenis_Catering=%s WHERE ID_Catering=%s"
        val_c = (Porsi, Jenis_Catering, ID_Catering)
        mycursor.execute(sql_c, val_c)
        mydb.commit()

        sql_l = """
            UPDATE layanan l
            JOIN catering c ON l.ID_Layanan = c.ID_Layanan
            SET l.Nama=%s, l.Harga=%s
            WHERE c.ID_Catering=%s
        """
        val_l = (Nama, Harga, ID_Catering)
        mycursor.execute(sql_l, val_l)
        mydb.commit()

    @staticmethod
    def DeleteCatering(ID_Catering):
        mycursor.execute("SELECT ID_Layanan FROM catering WHERE ID_Catering=%s", (ID_Catering,))
        ID_Layanan = mycursor.fetchone()[0]

        mycursor.execute("DELETE FROM catering WHERE ID_Catering=%s", (ID_Catering,))
        mycursor.execute("DELETE FROM layanan WHERE ID_Layanan=%s", (ID_Layanan,))
        mydb.commit()
    
    @staticmethod
    def get_all2():
        cursor = mydb.cursor()
        query = "SELECT ID_Ctering, Nama, Harga FROM catering"
        cursor.execute(query)
        return cursor.fetchall()
