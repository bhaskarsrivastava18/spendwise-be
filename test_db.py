from core.database import engine
try:
    conn=engine.connect()
    print("Engine connected successfully")
    conn.close()
except Exception as e:
    print("Connection failed",e)
