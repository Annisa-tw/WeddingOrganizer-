import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="WO"
)

class DetailPemesanan:
    @staticmethod
    def insert(ID_Pemesanan, ID_Catering, ID_Dekorasi, Harga):
        cursor = mydb.cursor()
        sql = """
            INSERT INTO detail_pemesanan
            (ID_Pemesanan, ID_Catering, ID_Dekorasi, Harga)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql, (
            ID_Pemesanan,
            ID_Catering,
            ID_Dekorasi,
            Harga
        ))
        mydb.commit()

    @staticmethod
    def tambah_detail(ID_Pemesanan, Nama, Jenis, Harga):
        cursor = mydb.cursor()
        query = """
            INSERT INTO detail (ID_Pemesanan, Nama_Item, Jenis_Item, Harga)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (ID_Pemesanan, Nama, Jenis, Harga))
        mydb.commit()

    @staticmethod
    def delete_by_pemesanan(id_pemesanan):
        cursor = mydb.cursor()
        sql = "DELETE FROM detail WHERE ID_Pemesanan = %s"
        cursor.execute(sql, (id_pemesanan,))
        mydb.commit()

