import sqlite3 as sql

def insertcmnt(name,dat,topic,cnt,mail):
    con = sql.connect("database.db")    
    cur = con.cursor()
    cur.execute("INSERT INTO cmt (name,topic,cnt,dat,mail) VALUES (?,?,?,?,?)", (name,topic,cnt,dat,mail))
    con.commit()
    con.close()
    return " Success in adding feedbacks ,...! "

def retrievecmnts():
	con = sql.connect("database.db")
	cur = con.cursor()
	cur.execute("SELECT * FROM cmt")
	cmnts = cur.fetchall()
	con.close()
	return cmnts