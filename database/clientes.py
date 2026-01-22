CLIENTES = [
    {'id': 1, 'nome': 'João Silva', 'email': 'joao.silva@example.com'},
    {'id': 2, 'nome': 'Maria Silva', 'email': 'maria.silva@example.com'},
    {'id': 3, 'nome': 'Mario Carvalho', 'email': 'mario.carvalho@example.com'},
    {'id': 4, 'nome': 'Gonçalo Ferreira', 'email': 'goncalo.ferreira@example.com'},
    {'id': 5, 'nome': 'Daniel Alvez', 'email': 'daniel.alvez@example.com'}
]

def get_clientes():
    return CLIENTES

def get_cliente_by_id(cliente_id):
    return next((cliente for cliente in CLIENTES if cliente['id'] == cliente_id), None)

def add_cliente(nome, email):
    new_id = max(cliente['id'] for cliente in CLIENTES) + 1 if CLIENTES else 1
    new_cliente = {'id': new_id, 'nome': nome, 'email': email}
    CLIENTES.append(new_cliente)
    return {'ok': True, 'cliente': new_cliente}

def update_cliente(cliente_id, nome, email):
    cliente = get_cliente_by_id(cliente_id)
    if cliente:
        cliente['nome'] = nome
        cliente['email'] = email
        return {'ok': True, 'cliente': cliente}
    return {'ok': False, 'cliente': None}

def delete_cliente(cliente_id):
    global CLIENTES
    cliente = get_cliente_by_id(cliente_id)
    if cliente:
        CLIENTES = [c for c in CLIENTES if c['id'] != cliente_id]
        return cliente
    return None