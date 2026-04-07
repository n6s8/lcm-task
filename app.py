from flask import Flask, request
from math import gcd

app = Flask(__name__)

def lcm(a, b):
    return abs(a * b) // gcd(a, b)

def is_natural(value):
    try:
        if not str(value).isdigit():
            return None
        n = int(value)
        if n <= 0:  
            return None
        return n
    except (ValueError, TypeError):
        return None

@app.route("/s8n6a6@gmail.com") 
def compute_lcm():
    x_raw = request.args.get("x")
    y_raw = request.args.get("y")

    x = is_natural(x_raw)
    y = is_natural(y_raw)

    if x is None or y is None:
        return "NaN", 200, {"Content-Type": "text/plain"}

    result = lcm(x, y)
    return str(result), 200, {"Content-Type": "text/plain"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
