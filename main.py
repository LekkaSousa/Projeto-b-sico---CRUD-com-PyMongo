from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["lidb"]
users = db["users"]


def criar_usuario(id_usuario, nome, idade):
    usuario = {"ID": id_usuario, "Nome": nome, "Idade": idade}
    resultado = users.insert_one(usuario)
    print(f"Usuário criado com ID: {resultado.inserted_id}")

def listar_usuarios():
    print("__ LISTANDO USUÁRIOS __")
    for usuario in users.find():
        print(usuario)

def atualizar_usuario(id_usuario, novo_nome, nova_idade):
    resultado = users.update_one(
        {"ID": id_usuario},
        {"$set": {"Nome": novo_nome, "Idade": nova_idade}}
    )
    if resultado.matched_count > 0:
        print(f"Usuário '{novo_nome}' atualizado para idade {nova_idade}.")
    else:
        print("Usuário não encontrado para atualização.")


def deletar_usuario(id_usuario):
    resultado = users.delete_one({"ID": id_usuario})
    if resultado.deleted_count > 0:
        print(f"Usuário com ID '{id_usuario}' deletado com sucesso.")
    else:
        print("Usuário não encontrado para exclusão.")

if __name__ == "__main__":
    id_teste = "D1"

    criar_usuario(id_teste, "Ash", 30)
    listar_usuarios()
    atualizar_usuario(id_teste, "Ash Ketchup", 31)
    listar_usuarios()
    deletar_usuario(id_teste)
    listar_usuarios()
