import pymysql
# 打开连接
# conn=pymysql.connect(host="127.0.0.1",port=3306,user="root",password="xiaobao",database="bookdb")
# cursor=conn.cursor()
# rows=cursor.execute("select * from t_book")
# print(rows)
# data=cursor.fetchall() #拿执行完语句后的所有结果
# print(data)
# #关闭连接
# conn.close()


conn=pymysql.connect(host="127.0.0.1",port=3306,user="root",password="xiaobao",database="bookdb")
cursor=conn.cursor()
rows=cursor.execute("insert into t_book(name,price,publish_date,pages) values('java web',59.3,'2025-12-01',600);")
print(rows)
conn.commit()
#关闭连接
conn.close()