from db import conectar
#inserir dado:
def inserir_produto(nome, preco, qtd):
    conexao =conectar()
    cursor = conexao.cursor()

    sql="INSERT INTO produtos (nome,preco,qtd)VALUES(%s,%s,%s)"
    valores = (nome, preco,qtd)

    cursor.execute(sql,valores)
    conexao.commit()

    cursor.close()
    conexao.close()

    return "produto cadastrado!"

novoProduto = inserir_produto("ypioca", 14.9 ,59 )
#print(novoProduto)

# ler dados:
def listar_produtos():
    conexao= conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return produtos

#print(listar_produtos())

#deletar:

def remover_produto(id):
    conexao=conectar()
    cursor=conexao.cursor()

    sql ="DELETE FROM produtos WHERE id=%s"
    cursor.execute(sql,(id,))
    conexao.commit()

    cursor.close()
    conexao.close()

    return "produto removido com sucesso!"

#print(remover_produto(1))

#Atualizar:
def atualiza_produto(id,nome=None, preco=None, qtd= None):
    conexao = conectar()
    cursor = conexao.cursor()

    listaCampos = []
    valores=[]

    if nome is not None:
            listaCampos.append("nome=%s")
            valores.append(nome)

    if preco is not None:
            listaCampos.append("preco=%s")
            valores.append(preco)

    if qtd is not None:
            listaCampos.append("qtd =%s")
            valores.append(qtd)
        
    if not listaCampos:
            return "nada a atualizar!"

    sql =f"UPDATE produtos SET{",".join(listaCampos)} WHERE ID=%s"
    valores.append(id)

    cursor.execute(sql,tuple(valores))
    conexao.commit()

    cursor.close()
    conexao.close()

    return "Produto atualizado !"
print(atualiza_produto(2,"cucuz"))