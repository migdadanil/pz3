import mysql.connector


class Database:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="mysql.65e3ab49565f.hosting.myjino.ru",
            user="j30084097_137",
            password="Gruppa137",
            database="j30084097_137",
        )
        self.cursor = self.connection.cursor(dictionary=True)

    def create(self, table, data):
        columns = ", ".join(data.keys())
        values = ", ".join(["%s"] * len(data))
        query = f"INSERT INTO {table} ({columns}) VALUES ({values})"
        self.cursor.execute(query, list(data.values()))
        self.connection.commit()
        return self.cursor.lastrowid

    def read(self, table, condition=None):
        query = f"SELECT * FROM {table}"
        if condition:
            query += f" WHERE {condition}"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def update(self, table, data, condition):
        set_clause = ", ".join([f"{k} = %s" for k in data.keys()])
        query = f"UPDATE {table} SET {set_clause} WHERE {condition}"
        self.cursor.execute(query, list(data.values()))
        self.connection.commit()

    def delete(self, table, condition):
        query = f"DELETE FROM {table} WHERE {condition}"
        self.cursor.execute(query)
        self.connection.commit()

    def close(self):
        self.cursor.close()
        self.connection.close()
