from flask import Flask,render_template,redirect,request,url_for,session
import mysql.connector

con = mysql.connector.connect(host="localhost",username="root",password="Shingarwade@28",database="MyCakeShopdb")

def homepage():
  #-----------cakes--------------
  sql = "select * from cat_cake_vw"
  cursor = con.cursor()
  cursor.execute(sql)
  cakes = cursor.fetchall()

  #---------Categories---------
  sql = "select * from category"
  cursor = con.cursor()
  cursor.execute(sql)
  cats = cursor.fetchall()

  return render_template("homepage.html",cakes=cakes,cats=cats)


def ViewCakes(cid):    
    sql = "select * from cat_cake_vw where cid=%s"
    val=(cid,)
    cursor = con.cursor()
    cursor.execute(sql,val)
    cakes = cursor.fetchall()

    #---------Categories---------
    sql = "select * from category"
    cursor = con.cursor()
    cursor.execute(sql)
    cats = cursor.fetchall()

    return render_template("homepage.html",cakes=cakes,cats=cats)
    


def ViewDetails(cakeid):
    if request.method == "GET":
        sql = "select * from cat_cake_vw where cakeid=%s"
        val=(cakeid,)
        cursor = con.cursor()
        cursor.execute(sql,val)
        cake = cursor.fetchone()

       #---------Categories---------
        sql = "select * from category"
        cursor = con.cursor()
        cursor.execute(sql)
        cats = cursor.fetchall()

        return render_template("viewdetails.html",cake=cake, cats=cats)

    else:
        if "username" in session:
            username = session["username"]
            qty = request.form["qty"]
            cakeid = request.form["cakeid"]

            sql = "INSERT INTO mycart (cake_id, username, qty) VALUES (%s, %s, %s)"
            val = (cakeid, username, qty)

            cursor = con.cursor()
            cursor.execute(sql, val)
            con.commit()

            return redirect(url_for("showCart"))
        else:
            return redirect(url_for("login"))



def showCart():
    if "username" not in session:
        return redirect(url_for("login"))

    username = session["username"]
    cursor = con.cursor()

    # ----------- FETCH CART ITEMS WITH DETAILS -----------
    sql = """
    SELECT 
        c.cake_name,
        c.description,
        c.price,
        c.image_url,
        m.qty,
        (c.price * m.qty) AS subtotal
    FROM mycart m
    JOIN cat_cake_vw c ON m.cake_id = c.cakeid
    WHERE m.username = %s
    """
    cursor.execute(sql, (username,))
    items = cursor.fetchall()

    # ----------- CALCULATE TOTAL -----------
    sql = """
    SELECT COALESCE(SUM(c.price * m.qty), 0)
    FROM mycart m
    JOIN cat_cake_vw c ON m.cake_id = c.cakeid
    WHERE m.username = %s
    """
    cursor.execute(sql, (username,))
    total = cursor.fetchone()[0]

    # ----------- COUNT ITEMS -----------
    sql = "SELECT COUNT(*) FROM mycart WHERE username=%s"
    cursor.execute(sql, (username,))
    item_count = cursor.fetchone()[0]

    # ----------- FETCH CATEGORIES (if needed) -----------
    sql = "SELECT * FROM category"
    cursor.execute(sql)
    cats = cursor.fetchall()

    # ----------- STORE IN SESSION (optional) -----------
    session["total"] = total
    session["item_count"] = item_count

    # ----------- RENDER TEMPLATE -----------
    return render_template(
        "showCart.html",
        items=items,
        cats=cats,
        total=total,
        item_count=item_count
    )

def makepayment():
    if request.method == "GET":
        return render_template("MakePayment.html")
    else:
        card_no = request.form["card_no"]
        cvv = request.form["cvv"]
        expiry = request.form["expiry"]
        sql = "select count (*) from payment where cardno = %s and cvv = %s and expiry = %s"
        val = (card_no,cvv,expiry)
        cursor.execute(sql,val)
        count = int(cursor.fechone()[0])
        if count == 1:
            #card details are valid
            # perform the transiction
            amount = session["total"]
            sql1 = "update payment set balance = balance - %s where cardno = %s"#buyer
            sql2 = "update payment set balance + %s where cardno = 222" #Owner
            val1 = (amount,card_no)
            val2 = (amount,)
            cursor.exceute(sql1,val1)
            cursor.execute(sql2,val2)
            con.commit()
            return redirect(url_for("homepage"))
        else:
            message = "Invalid card details"
            return redirect(url_for("makepayment",message=message))





def login():
    if request.method == "GET":
        if "values" in request.args:
            message = request.args["values"]
        else:
            message = ""    
        return render_template("Login.html", message=message)

    else:
        uname = request.form["uname"]
        pwd = request.form["pwd"]

        if uname == "" or pwd == "":
            return redirect(url_for("login", values="Username and Password required"))

        sql = "select count(*) from UserInfo where username=%s and password=%s"
        val = (uname, pwd)
        cursor = con.cursor()
        cursor.execute(sql, val)
        count = int(cursor.fetchone()[0])

        if count == 1:
            session["username"] = uname
            cursor.close()
            return redirect(url_for("homepage"))
        else:
            session["username"]= uname
            cursor.close()
            return redirect(url_for("login", values="Invalid username or password"))

def signup():
    if request.method == "GET":
        if "values" in request.args:
            message = request.args["values"]
        else:
            message = ""    
        return render_template("Signup.html", message=message)

    else:
        uname = request.form["uname"]
        pwd = request.form["pwd"]

        if uname == "" or pwd == "":
            return redirect(url_for("signup", values="Username and Password required"))

        sql = "select count(*) from UserInfo where username=%s"
        val = (uname,)
        cursor = con.cursor()
        cursor.execute(sql, val)
        count = int(cursor.fetchone()[0])

        if count == 0:
            sql = "insert into UserInfo(username, password) values (%s, %s)"
            val = (uname, pwd)
            cursor.execute(sql, val)
            con.commit()

            # ✅ ADD THIS (auto login after signup)
            session["username"] = uname

            cursor.close()
            return redirect(url_for("homepage"))   # ✅ direct to homepage
        else:
            cursor.close()
            return redirect(url_for("signup", values="User already present"))

def logout():
    session.pop("username", None)
    return redirect(url_for("homepage"))            