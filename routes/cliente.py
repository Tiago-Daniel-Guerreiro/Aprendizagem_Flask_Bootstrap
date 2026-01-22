from flask import Blueprint, render_template, request
from database.clientes import get_cliente_by_id, get_clientes, add_cliente, update_cliente, delete_cliente

cliente_route = Blueprint('cliente', __name__)

@cliente_route.route('/')
def listar_clientes():
    return render_template('listar_clientes.html', clientes=get_clientes())

@cliente_route.route('/', methods=['POST'])
def adicionar_cliente():
    data = request.get_json()
    if not data or "nome" not in data or "email" not in data:
        return {"error": "Nome e email são obrigatórios"}, 400
    
    result = add_cliente(data["nome"], data["email"])
    return render_template('info_cliente.html', cliente=result["cliente"])

@cliente_route.route('/new')
def cliente_form():
    return render_template('modal_form.html')

@cliente_route.route('/<int:id>')
def detalhes_cliente(id):
    return render_template('info_cliente.html', cliente=get_cliente_by_id(id))

@cliente_route.route('/<int:id>/edit')
def editar_cliente_form(id):
    return render_template('modal_form.html', action="edit", cliente=get_cliente_by_id(id))

@cliente_route.route('/<int:id>/update')
def atualizar_cliente_form(id):
    return render_template('form_cliente.html', action="update", cliente=get_cliente_by_id(id))

@cliente_route.route('/<int:id>/delete')
def deletar_cliente_form(id):
    return render_template('modal_form.html', action="delete", cliente=get_cliente_by_id(id))

@cliente_route.route('/<int:id>/update', methods=['PUT'])
def atualizar_cliente(id):
    data = request.get_json()
    if not data or "nome" not in data or "email" not in data:
        return {"error": "Nome e email são obrigatórios"}, 400
    
    result = update_cliente(id, data["nome"], data["email"])
    return render_template('info_cliente.html', cliente=result["cliente"])

@cliente_route.route('/<int:id>/delete', methods=['DELETE'])
def remover_cliente(id):
    delete_cliente(id)
    return ' '
