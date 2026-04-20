import logging
from flask import Flask, request

logging.basicConfig(level=logging.INFO)
logging.getLogger("werkzeug").setLevel(logging.WARNING)
logger = logging.getLogger("Requestor")

app = Flask(__name__)


@app.route("/rest/assignment/requestor", methods=["GET", "POST", "PUT", "DELETE"])
def handle_message():
    logger.info(f"""
Receive message:
                Replier: / {request.get_data(as_text=True)} /"""
                )
    return "OK", 200


if __name__ == "__main__":
    app.run(host="localhost", port=10000)
