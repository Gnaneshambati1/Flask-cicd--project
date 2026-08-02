from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Flask CI/CD Project</title>
    </head>
    <body style="text-align:center;font-family:Arial;margin-top:100px;">
        <h1>🚀 Flask CI/CD Pipeline</h1>
        <h2>Successfully Deployed using GitHub Actions</h2>
        <h3>Hosted on AWS EC2</h3>
        <p>Automatic deployment after Pull Request merge.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
