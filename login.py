import streamlit as st
import mysql.connector
mydb= mysql.connector.connect(
    host="localhost",
    user="root",
    password="student",
    database="ecommerce"
)
mycursor= mydb.cursor()
st.title("E-Commerce Website")
st.header("-----REGISTRATION------")
uname=st.text_input("Enter Username")
password=st.text_input("Enter Password",type="password")
address=st.text_input("Enter Address")

if st.button("Register"):
    sql = "INSERT INTO registration (uname, password, address) VALUES (%s, %s, %s)"
    values = (uname, password, address)
    try:
        mycursor.execute(sql, values)
        mydb.commit()
        st.success("Registraction Successful")
    except mysql.connector.Error as err:
        mydb.rollback()
        st.error("Registraction Error:{err}")
st.header("----LOGIN----")
username=st.text_input("Login Username")
user_password=st.text_input("Login Password",type="password")

if st.button("Login"):
    sql="SELECT*FROM registration Where uname=%s and password=%s"
    values=(username,user_password)
    mycursor.execute(sql,values)
    result=mycursor.fetchone()
    if result:
        st.success("Welcome to E-Commerce Website...")
        st.balloons()
    else:
        st.error("Sorry!Better Luck Next Time!")

mycursor.close()
mydb.close()
