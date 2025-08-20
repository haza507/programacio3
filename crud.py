import flet as ft
import mysql.connector

#conection to db
mydb = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='',
    port=3306,
    database="restaurante")
cursor = mydb.cursor()

def main(page: ft.Page):
    page.title = "Flet GRUD"
    txtName = ft.TextField(label="name")
    txtAge = ft.TextField(label="age")
    #crear datos para editar
    edit_txtName = ft.TextField(label="name")
    edit_txtAge = ft.TextField(label="age")
    edit_id = ft.Text()
    mydata = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text('id')),
            ft.DataColumn(ft.Text('name')),
            ft.DataColumn(ft.Text('age')),
            ft.DataColumn(ft.Text('action')),
        ],
        rows=[]
    )
    
    #funcion eliminar
    def deletebtn(e):
        print(f"tu selecionaste el id {e.control.data['id']}")
        try:
            sql = "DELETE FROM personas WHERE id = %s"
            val = (e.control.data['id'],)
            cursor.execute(sql,val)
            mydb.commit()
            print("Elimisate !!")
            mydata.rows.clear()
            load_data()
            page.snack_bar = ft.SnackBar(ft.Text("Data eliminada",size=30),
                                         bgcolor="red"
                                         )
            page.snack_bar.open = True
            page.update()
        except Exception as e:
            print(e)
            print("Error al eliminar")  
   
    def savedata(e):
        try:
           
            sql = "UPDATE personas SET age= %s, name= %s WHERE id=%s"
            val = (edit_txtAge.value, edit_txtName.value, edit_id.value)
            cursor.execute(sql, val)
            mydb.commit()
            print("editar la data")
            dialog.open = False
            page.update()
            #limpiar cuadro de texto
            edit_txtName.value = ""
            edit_txtAge.value = ""
            edit_id.value = ""
            mydata.rows.clear()
            load_data()
            page.snack_bar = ft.SnackBar(ft.Text("Data editada",size=30),bgcolor="green")
            page.snack_bar.open = True
            page.update()
        except Exception as e:
            print(e)
            print("Error updating")

    #crear cuadro de texto
    dialog = ft.AlertDialog(title=ft.Text("Editar Data"),content=ft.Column([edit_txtName, edit_txtAge]),actions=[ft.TextButton("Save",on_click=savedata)])
    
   
    #funcion editar
    def editbtn(e):
        
        edit_txtName.value = e.control.data['name']
        edit_txtAge.value = e.control.data['age']
        edit_id.value = e.control.data['id']
        page.dialog = dialog
        dialog.open =  True
        page.update()
        print("actualizar")
        
       
       
    def load_data():
        cursor.execute("SELECT * FROM personas")
        result = cursor.fetchall()
       
        columns = [column[0] for column in cursor.description]
        rows = [dict(zip(columns,row)) for row in result]
       
        #llenar y agregar la lista
       
        for row in rows:
            print(f"data {row}")
            mydata.rows.append(
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text(row['id'])),
                    ft.DataCell(ft.Text(row['name'])),
                    ft.DataCell(ft.Text(row['age'])),
                    ft.DataCell(ft.Row([ft.IconButton("create",icon_color="yellow",data=row,on_click=editbtn),
                                            ft.IconButton("delete",icon_color="red",data=row,on_click=deletebtn),
                                            
                                            ])),
                    ])
                )
        page.update()
    def add_db(e):
        try:
            sql = "INSERT INTO personas (name,age) VALUES(%s,%s)"
            val = (txtName.value, txtAge.value)
            cursor.execute(sql,val)
            mydb.commit()
            print(cursor.rowcount,"You record insert !!!")
            mydata.rows.clear()
            load_data()
            #and show snacbar
            page.snack_bar = ft.SnackBar(ft.Text("Data success add",size=30),bgcolor="green")
            page.snack_bar.open = True
            page.update()
           
        except Exception as e:
            print(e)
            print ("error you code !!!")
        #limpiar cuadros de textos
        txtName.value = ""
        txtAge.value = ""
        page.update()
    page.add(
        ft.Column([txtName, txtAge,ft.ElevatedButton("add to db",on_click=add_db),mydata])
    )
    load_data()

ft.app(target=main)