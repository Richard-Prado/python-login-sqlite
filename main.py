from auth import validate_user
from database import insert_user, create_db


def login():
    print("fazer login ou criar conta?")

    criar_login = input("Login (1)\nCriar conta (2)\n")

    if criar_login == "1":
        print("criar usuario")
        username = input("nome de usuario: ")
        password = input("senha de usuario: ")

        result = validate_user(username, password)

        print(result)


    elif criar_login == "2":
        print("criar conta")
        username = input("nome de usuario: ")
        password = input("senha de usuario: ")

        result = insert_user(username, password)

        print(result)

        resultValidate = validate_user(username, password)

        print(resultValidate)

if __name__ == '__main__':
    create_db()
    login()