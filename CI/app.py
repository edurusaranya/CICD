from flask import Flask, jsonify, render_template
import socket
import os
import datetime
import math

app = Flask(__name__)

APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")
ENVIRONMENT = os.environ.get("ENVIRONMENT", "development")


@app.route("/")
def home():
    return render_template(
        "index.html",
        version=APP_VERSION,
        environment=ENVIRONMENT,
        hostname=socket.gethostname(),
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "hostname": socket.gethostname(),
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "app": "CI/CD Pipeline Demo",
        "author": "CodTech DevOps Internship",
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "tech_stack": ["Python", "Flask", "GitHub Actions", "Docker", "Pytest"],
        "pipeline_stages": ["lint", "test", "build", "deploy"],
    }), 200


@app.route("/api/calculator/<operation>/<float:a>/<float:b>")
def calculator(operation, a, b):
    """Simple calculator — used to demonstrate unit tests in CI."""
    ops = {
        "add":      lambda x, y: x + y,
        "subtract": lambda x, y: x - y,
        "multiply": lambda x, y: x * y,
    }
    if operation == "divide":
        if b == 0:
            return jsonify({"error": "Division by zero"}), 400
        result = a / b
    elif operation in ops:
        result = ops[operation](a, b)
    else:
        return jsonify({"error": f"Unknown operation: {operation}"}), 400

    return jsonify({
        "operation": operation,
        "a": a,
        "b": b,
        "result": result,
    }), 200


@app.route("/api/stats")
def stats():
    """Returns some stats — used to demonstrate integration tests."""
    numbers = [10, 20, 30, 40, 50]
    mean = sum(numbers) / len(numbers)
    variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
    return jsonify({
        "numbers": numbers,
        "count": len(numbers),
        "sum": sum(numbers),
        "mean": mean,
        "std_dev": round(math.sqrt(variance), 4),
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=(ENVIRONMENT == "development"))
