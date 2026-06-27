import sqlite3
import pandas as p

conn = sqlite3.connect("database.db")

print(p.read_sql_query("""SELECT * FROM sqlite_master Where type ='table'""",conn))

print(p.read_sql_query("""SELECT * FROM Orders;""",conn))

print(p.read_sql_query("""SELECT * from Orders ORDER BY purch_amt DESC;""",conn))

print(p.read_sql_query("""SELECT DISTINCT(ord_date) from Orders ORDER BY ord_date;""",conn))

print(p.read_sql_query("""SELECT AVG(purch_amt) as "AVG cost" ,customer_id from Orders GROUP BY customer_id""",conn))

conn.close()
