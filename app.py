from flask import Flask
from logger import logger

app = Flask(__name__)

@app.route("/")
def home():

    logger.info("Homepage accessed")

    return {
        "service": "flask_application",
        "status": "running"
    }


@app.route("/error")
def error():

    logger.error("Fake error occurred")

    return {"error": "Something went wrong"}


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=6000,
        debug=True
    )