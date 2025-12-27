import mysql.connector

from Data.Layanan import Layanan

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="WO"
)
mycursor = mydb.cursor()

class Dekorasi(Layanan):
    def __init__(self, Nama, Harga, Warna, Ukuran):
        super().__init__(Nama, Harga, "Dekorasi")
        self.Warna = Warna
        self.Ukuran = Ukuran  

    @staticmethod
    def InsertDekorasi(Nama, Warna, Harga, Ukuran):
        ID_Layanan = Layanan.InsertLayanan(Nama, Harga, "Dekorasi")
        sql = "INSERT INTO dekorasi (ID_Layanan, Warna, Ukuran) VALUES (%s, %s, %s)"
        val = (ID_Layanan, Warna, Ukuran)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def get_all():
        sql = """
            SELECT d.ID_Dekorasi, l.Nama, l.Harga, d.Warna, d.Ukuran
            FROM dekorasi d
            JOIN layanan l ON d.ID_Layanan = l.ID_Layanan
        """
        mycursor.execute(sql)
        return mycursor.fetchall()

    @staticmethod
    def UpdateDekorasi(ID_Dekorasi, Nama, Warna, Harga, Ukuran):
        sql_d = "UPDATE dekorasi SET Warna=%s, Ukuran=%s WHERE ID_Dekorasi=%s"
        val_d = (Warna, Ukuran, ID_Dekorasi)
        mycursor.execute(sql_d, val_d)
        mydb.commit()

        sql_l = """
            UPDATE layanan l
            JOIN dekorasi d ON l.ID_Layanan = d.ID_Layanan
            SET l.Nama=%s, l.Harga=%s
            WHERE d.ID_Dekorasi=%s
        """
        val_l = (Nama, Harga, ID_Dekorasi)
        mycursor.execute(sql_l, val_l)
        mydb.commit()

    @staticmethod
    def DeleteDekorasi(ID_Dekorasi):
        mycursor.execute("SELECT ID_Layanan FROM dekorasi WHERE ID_Dekorasi=%s", (ID_Dekorasi,))
        ID_Layanan = mycursor.fetchone()[0]

        mycursor.execute("DELETE FROM dekorasi WHERE ID_Dekorasi=%s", (ID_Dekorasi,))
        mycursor.execute("DELETE FROM layanan WHERE ID_Layanan=%s", (ID_Layanan,))
        mydb.commit()

    @staticmethod
    def get_by_id(ID_Dekorasi):
        cursor = mydb.cursor()
        query = """
            SELECT d.ID_Dekorasi, l.Nama, l.Harga, d.Warna, d.Ukuran
            FROM dekorasi d
            JOIN layanan l ON d.ID_Layanan = l.ID_Layanan
            WHERE d.ID_Dekorasi = %s
        """
        cursor.execute(query, (ID_Dekorasi,))
        return cursor.fetchone()

    @staticmethod
    def get_all2():
        cursor = mydb.cursor()
        query = "SELECT ID_Dekorasi, Nama, Harga FROM dekorasi"
        cursor.execute(query)
        return cursor.fetchall()
    
    @staticmethod
    def InsertDekorasi2(ID_Layanan, Warna, Ukuran):
        cursor = mydb.cursor()
        sql = """
            INSERT INTO dekorasi (ID_Layanan, Warna, Ukuran)
            VALUES (%s, %s, %s)
        """
        cursor.execute(sql, (ID_Layanan, Warna, Ukuran))
        mydb.commit()