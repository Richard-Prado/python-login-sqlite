from database import get_user


def validate_user(username,password):
    user = get_user(username)
    if user is None:
        return "usuario não encontrado"

    if password != user[2]:
        return "a senha esta incorreta"




    return user[1] + " entrou"