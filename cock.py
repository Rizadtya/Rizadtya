from quart import Quart

from blueprints.frontend import frontend

q = Quart(__name__)

q.register_blueprint(frontend)

if __name__ == "__main__":
    q.run(host="0.0.0.0", port=7020)