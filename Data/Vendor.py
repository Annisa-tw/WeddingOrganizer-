import mysql.connector

from Data.User import User

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="wo"
)
mycursor = mydb.cursor()

class Vendor(User):
    def __init__(self, Nama, Username, Password, Alamat, No_Telfon):
        super().__init__(Nama, Username, Password, "vendor")
        self.Alamat = Alamat
        self.No_Telfon = No_Telfon

    @staticmethod
    def InsertVendor(ID_User, Alamat, No_Telfon):
        sql = "INSERT INTO vendor (ID_User, Alamat, No_Telfon) VALUES (%s, %s, %s)"
        val = (ID_User, Alamat, No_Telfon)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def get_all():
        sql = """
            SELECT vendor.ID_Vendor, user.Nama, user.Username, vendor.Alamat, vendor.No_Telfon
            FROM vendor
            JOIN user ON vendor.ID_User = user.ID_User
        """
        mycursor.execute(sql)
        return mycursor.fetchall()

    @staticmethod
    def get_by_id(ID_Vendor):
        sql = """
            SELECT vendor.ID_Vendor, user.Nama, user.Username, user.Password, vendor.No_Telfon, vendor.Alamat
            FROM vendor
            JOIN user ON vendor.ID_User = user.ID_User
            WHERE vendor.ID_Vendor = %s
        """
        val = (ID_Vendor,)
        mycursor.execute(sql, val)
        return mycursor.fetchone()

    @staticmethod
    def UpdateVendor(ID_Vendor, Nama, Username, Password, Alamat, No_Telfon):
        # update user dulu
        sql_user = "UPDATE user SET Nama=%s, Username=%s, Password=%s WHERE ID_User=(SELECT ID_User FROM vendor WHERE ID_Vendor=%s)"
        val_user = (Nama, Username, Password, ID_Vendor)
        mycursor.execute(sql_user, val_user)

        # update vendor
        sql_vendor = "UPDATE vendor SET Alamat=%s, No_Telfon=%s WHERE ID_Vendor=%s"
        val_vendor = (Alamat, No_Telfon, ID_Vendor)
        mycursor.execute(sql_vendor, val_vendor)

        mydb.commit()

    @staticmethod
    def DeleteVendor(ID_Vendor):
        sql = "DELETE FROM vendor WHERE ID_Vendor=%s"
        val = (ID_Vendor,)
        mycursor.execute(sql, val)
        mydb.commit()
