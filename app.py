from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🚀 Flask CI/CD Project</h1>
    <h2>Successfully Deployed using GitHub Actions</h2>
    <p>Hosted on AWS EC2</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
