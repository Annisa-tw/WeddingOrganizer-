import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="wo"
)
mycursor = mydb.cursor()

class User:
    def __init__(self, Nama, Username, Password, Role):
        self.nama = Nama
        self.username = Username
        self.password = Password
        self.role = Role

    @staticmethod
    def Login (Username, Password):
        sql = "SELECT Role FROM user WHERE Username=%s AND Password=%s"
        val = (Username, Password)
        mycursor.execute(sql, val)
        result = mycursor.fetchone()
        if result:
            return result[0]
        return None
    
    @staticmethod
    def get_all():
        sql = "SELECT ID_User, Nama, Username, Role FROM user"
        mycursor.execute(sql)
        return mycursor.fetchall()

    @staticmethod
    def InsertUser(Nama, Username, Password, Role):
        sql = "INSERT INTO user (Nama, Username, Password, Role) VALUES (%s, %s, %s, %s)"
        val = (Nama, Username, Password, Role)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def get_by_id(ID_User):
        sql = "SELECT ID_User, Nama, Username, Password, Role FROM user WHERE ID_User=%s"
        val = (ID_User,)
        mycursor.execute(sql, val)
        return mycursor.fetchone()

    @staticmethod
    def UpdateUser(ID_User, Nama, Username, Password, Role):
        sql = "UPDATE user SET Nama=%s, Username=%s, Password=%s, Role=%s WHERE ID_User=%s"
        val = (Nama, Username, Password, Role, ID_User)
        mycursor.execute(sql, val)
        mydb.commit()

    @staticmethod
    def DeleteUser(ID_User):
        sql = "DELETE FROM user WHERE ID_User=%s"
        val = (ID_User,)
        mycursor.execute(sql, val)
        mydb.commit()
    