# @author: YuZhangWang
# @date: 2023-09-06 13:59:54
# @link: https://yuzhang.wang/

from flask import Flask

app = Flask(__name__)


@app.route("/")
def HelloWorld():  # put application's code here
    return "Hello World!"


if __name__ == "__main__":
    app.run()
