from flask import Flask, jsonify
import time

app = Flask(__name__)


@app.route("/time", methods=["GET"])
def gettime():
    mytime = time.strftime("%H:%M:%S")
    # timedict = {
    #     "time": mytime
    # }
    return jsonify({"TIME": mytime})


if __name__ == "__main__":
    app.run(debug=True)
