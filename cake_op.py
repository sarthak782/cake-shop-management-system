from flask import Flask,render_template,redirect,request
import mysql.connector
from werkzeug.utils import secure_filename


con = mysql.connector.connect(host="localhost",username="root",password="Shingarwade@28",database="MyCakeShopdb")

from flask import request, render_template, redirect, url_for
from werkzeug.utils import secure_filename

def addCake():
    if request.method == "GET":
        # FIX: fetch categories (not cake table)
        sql = "SELECT * FROM category"
        cursor = con.cursor()
        cursor.execute(sql)
        cats = cursor.fetchall()
        return render_template("addCake.html", cats=cats)

    else:
        # FORM DATA
        cake_name = request.form["cake_name"]
        description = request.form["description"]
        price = request.form["price"]
        cid = request.form["cid"]

        # FILE UPLOAD
        f = request.files['image_url']
        filename = secure_filename(f.filename)

        # SAVE FILE IN STATIC FOLDER
        filepath = "static/Images/" + filename
        f.save(filepath)

        # STORE PATH IN DATABASE
        db_path = "Images/" + filename

        # INSERT INTO DATABASE
        cursor = con.cursor()
        sql = '''
            INSERT INTO cake (cake_name, description, price, image_url, cid)
            VALUES (%s, %s, %s, %s, %s)
        '''
        val = (cake_name, description, price, db_path, cid)

        try:
            cursor.execute(sql, val)
            con.commit()
        except Exception as e:
            print("Error:", e)

        return redirect(url_for("showAllCakes"))

def showAllCakes():
  sql = "select * from cat_cake_vw"
  cursor = con.cursor()
  cursor.execute(sql)
  cakes = cursor.fetchall()
  return render_template("showAllCakes.html",cakes=cakes)      
