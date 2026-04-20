import logging
from flask import Flask, request
import requests

logging.basicConfig(level=logging.INFO)
logging.getLogger("werkzeug").setLevel(logging.WARNING)
logger = logging.getLogger("Replier")

app = Flask(__name__)


@app.route("/rest/assignment/replier", methods=["GET", "POST", "PUT", "DELETE"])
def handle_message():
    logger.info(f"""
Receive message: 
/ {request.get_data(as_text=True)} /
                """)
    logger.info(f"""
Reply message:
                / This is my reply /"""
                )
    response = requests.post(
        url = "http://localhost:10000/rest/assignment/requestor",
        data = "This is my reply",
        headers = {"Content-Type": "text/plain"}
    )
    if response.status_code == 200:
        return "OK", 200
    else:
        return "KO", 400


if __name__ == "__main__":
    app.run(host="localhost", port=20000)
