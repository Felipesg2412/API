from flask import Flask, request, make_response, jsonify
from bd import carros

#Esse modelo do flask vai subir a nossa api locamente 
#Vamos instaciar o modelo flask na nossa variavel app
app = Flask('carros')

#modelo 1 - visualização de dados (get)
#1 - o que esse metodo vai fazer
# 2 - onde ele vai fazer 
@app.route('/carrinho', methods=['GET'])
def get_carros():
    return carros


# MEtodo 1 parte 2 - visualização de dados por id (get)

@app.route('/carrinho/<int:id_pam>', methods = ['GET'] )
def get_carro_id(id_pam):
    for car in carros:
        if car.get('id') == id_pam:
            return jsonify(car)
        

# #metodo 2 - Criar novos registros 
# #verificar os dados que estão passados na requisição e armazenar na nossa base 
@app.route('/carrinho', methods= ['POST'])
def criar_carro():
    car = request.json
    carros.append(car)
    return make_response(
        jsonify(
            mensagem = 'Carro cadastrado com sucesso !!',
            carrinho = car
        )
    )

#metodo 3 - deletar registros (DELETE)
@app.route('/carrinho/<int:id>', methods = ['DELETE'])
def excluir_carro(id):
    for indice, carro in enumerate(carros):
        if carro.get('id') == id:
            del carros[indice]
            return jsonify(
                {'mensagem': "carro excluído"}
            )


# metodo 4 - editar os registros (put)
@app.route('/carrinho/<int:id>', methods= ['PUT'])
def editar_carro(id):
    carro_alterado = request.get_json()
    for indice, carro, in enumerate(carros):
        if carro.get('id') == id:
            carros[indice].update(carro_alterado)
            return jsonify(
                carros[indice]
                
                )

app.run(port=5000, host = 'localhost', debug =True)

#metodo 2 - Criar novos registros 
