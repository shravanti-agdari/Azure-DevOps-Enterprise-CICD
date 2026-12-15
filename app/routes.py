
from flask import Blueprint, jsonify

# Create the main application Blueprint
main = Blueprint("main", __name__)


@main.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "ABC Financial Services",
        "message": "Application is running successfully",
        "version": "1.0.0"
    })


@main.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "application": "ABC Financial Services"
    }), 200
