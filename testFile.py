from db_connect import get_connection

with get_connection() as conn:
    cur = conn.cursor()
    cur.execute("SELECT year FROM books")
    stroki = cur.fetchall()
    print(stroki)
    stroki2 = str(stroki)
    x = stroki2.replace(",)","")
    y = x.replace("(", "")
    nums = list(map(int,y.replace("[","").replace("]","").split(",")))
    print(nums)
