
from flask_openapi3 import OpenAPI, Info
from flask_cors import CORS
from database import Base, engine
from models import Concurso
from routes import api

info = Info(
    title="Radar de Concursos API",
    version="1.0.0",
    description="API para gerenciamento de concursos públicos."
)

app = OpenAPI(__name__, info=info)

CORS(app)

Base.metadata.create_all(bind=engine)

app.register_api(api)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
