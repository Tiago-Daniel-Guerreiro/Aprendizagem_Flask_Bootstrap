from flask import Flask, url_for, Blueprint, abort, render_template
from jinja2 import TemplateNotFound
from routes.cliente import cliente_route
from routes.home import home_route

app = Flask(__name__)

app.register_blueprint(home_route)
app.register_blueprint(cliente_route, url_prefix='/clientes')

if __name__ == '__main__':
    app.run(debug=True)

# Desenvolvimento Web com Flask e Python (#3) - Blueprint/CRUD/Bootstrap/Cru.js
# Programador Python
# https://www.youtube.com/@programadorpython