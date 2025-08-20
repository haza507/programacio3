from conet import verificar_conexion
def main():
    if verificar_conexion():
        print("Puedes continuar con el app")
    else:
        print("fallo la conexión a la base de atos. detén la app")
        
if __name__ =="__main__":
    main()