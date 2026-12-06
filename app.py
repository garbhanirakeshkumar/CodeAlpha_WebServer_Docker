from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>CodeAlpha DevOps Internship</h1>
    <h2>Web Server using Docker</h2>
    <p>Successfully deployed using a Docker container!</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
