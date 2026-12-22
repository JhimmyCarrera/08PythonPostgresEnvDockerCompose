from modelos import Base, User, get_engine, get_session

def create_table() -> None:
    engine = get_engine()
    Base.metadata.create_all(engine)
    print("Tabla creada.")

def insert_data() -> None:
    session = get_session()
    try:
        listado = [
            User(name="Jhimmy", email="jhimmy.carrera@example.com"),
            User(name="María", email="maria.garcia@example.com"),
            User(name="Carlos", email="carlos.lopez@example.com"),
            User(name="Ana", email="ana.martinez@example.com"),
            User(name="Luis", email="luis.hernandez@example.com")
        ]
        users_to_add=[]
        for user in listado:
            exist = session.query(User).filter_by(email=user.email).first()
            if not exist:
                users_to_add.append(user)
        if users_to_add:
          session.add_all(users_to_add)
          session.commit()
          print(f"Datos insertados: {len(users_to_add)}")
        else:
          print("No se insertaron datos, todos los usuarios ya existen.")
    except Exception as e:
        session.rollback()
        print(f"Error al insertar datos: {e}")
        raise
    finally:
        session.close()

if __name__ == "__main__":
    create_table()
    insert_data()