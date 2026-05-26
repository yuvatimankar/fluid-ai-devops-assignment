from flask import Flask
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis-service")

try:
    r = redis.Redis(host=redis_host, port=6379)
    r.ping()
    print("Connected to Redis")
except Exception as e:
    print(f"Redis connection failed: {e}")

@app.route("/")
def home():
    return "Fluid AI DevOps Assignment Running!"

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)