
from flask import Flask

app = Flask(__name__)

app.config.from_mapping(
    SECRET_KEY="dev"
)

app.config.from_prefixed_env()

@app.route("/")
def index():
    return "Hello, World!"

if __name__ == "__main__":
    app.run(debug=True)
