import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="WO"
)

class Pemesanan:

    @staticmethod
    def tambah_pemesanan(Nama_Pelanggan, Alamat, No_Telfon, Nama_Pesanan, Total_Harga):
        cursor = mydb.cursor()
        sql = """
            INSERT INTO pemesanan
            (Nama_Pelanggan, Alamat, No_Telfon, Nama_Pesanan, Total_Harga)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (
            Nama_Pelanggan,
            Alamat,
            No_Telfon,
            Nama_Pesanan,
            Total_Harga
        ))
        mydb.commit()
        return cursor.lastrowid

    @staticmethod
    def update_total(ID_Pemesanan, Total):
        """
        Update total_harga setelah menambahkan item
        """
        cursor = mydb.cursor()
        sql = """
            UPDATE pemesanan
            SET Total_Harga = %s
            WHERE ID_Pemesanan = %s
        """
        cursor.execute(sql, (Total, ID_Pemesanan))
        mydb.commit()

    @staticmethod
    def get_all():
        """
        Ambil semua data pemesanan
        """
        cursor = mydb.cursor()
        sql = """
            SELECT ID_Pemesanan, Nama_Pelanggan, Alamat, No_Telfon, Nama_Pesanan, Total_Harga
            FROM pemesanan
            ORDER BY ID_Pemesanan DESC
        """
        cursor.execute(sql)
        return cursor.fetchall()

    @staticmethod
    def get_by_id(ID_Pemesanan):
        """
        Ambil data pemesanan berdasarkan id
        """
        cursor = mydb.cursor()
        sql = """
            SELECT ID_Pemesanan, Nama_Pelanggan, Alamat, No_Telfon, Nama_Pesanan, Total_Harga
            FROM pemesanan
            WHERE ID_Pemesanan = %s
        """
        cursor.execute(sql, (ID_Pemesanan,))
        return cursor.fetchone()

    @staticmethod
    def update(Nama_Pelanggan, Alamat, No_Telfon, Nama_Pesanan, Total_Harga):
        """
        Update data pemesanan
        """
        cursor = mydb.cursor()
        sql = """
            UPDATE pemesanan
            SET Nama_Pelanggan=%s, Alamat=%s, No_Telfon=%s, Nama_Pesanan=%s, Total_Harga=%s
            WHERE ID_Pemesanan=%s
        """
        val = (Nama_Pelanggan, Alamat, No_Telfon, Nama_Pesanan, Total_Harga)
        cursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def delete(ID_Pemesanan):
        cursor = mydb.cursor()
        sql = "DELETE FROM pemesanan WHERE ID_Pemesanan = %s"
        cursor.execute(sql, (ID_Pemesanan,))
        mydb.commit()


    @staticmethod
    def get_all_pemesanan():
        cursor = mydb.cursor()
        query = """
            SELECT ID_Pemesanan, Nama_Pelanggan, Alamat, No_Telfon, Nama_Pelanggan, Total_Harga
            FROM pemesanan
            ORDER BY ID_Pemesanan DESC
        """
        cursor.execute(query)
        return cursor.fetchall()
    
    @staticmethod
    def get_total(ID_Pemesanan):
        cursor = mydb.cursor()
        query = """
            SELECT COALESCE(SUM(Harga), 0)
            FROM detail
            WHERE ID_Pemesanan = %s
        """
        cursor.execute(query, (ID_Pemesanan,))
        return cursor.fetchone()[0]
    
    @staticmethod
    def get_by_pemesanan(ID_Pemesanan):
        cursor = mydb.cursor()
        query = """
            SELECT Jenis_Item, Nama_Pelanggan_Item, Harga
            FROM detail
            WHERE ID_Pemesanan = %s
        """
        cursor.execute(query, (ID_Pemesanan,))
        return cursor.fetchall()

