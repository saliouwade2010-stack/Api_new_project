from flask import Flask
from database import database
from routes import routes
from flasgger import Swagger
# initialise la DB
database()

app = Flask(__name__)
app.register_blueprint(routes)
# Lier le fichier swagger.yml
swagger = Swagger(app, template_file='swagger.yml')  # <-- ton YAML ici

if __name__ == "__main__":
    app.run(debug=True)  # <-- rien après ça