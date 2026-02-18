from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app)   # VERY IMPORTANT for frontend-backend connection

# ---------------- LOAD DATA ----------------
df = pd.read_csv("restaurant_data.csv")

# Check actual columns in CSV
print("Columns in CSV:", df.columns.tolist())

# Keep only columns that exist (avoids KeyError)
expected_cols = ["Name", "Location", "Cuisine", "Rating",
                 "Average Meal Price", "Service Quality", "Ambience Score"]

available_cols = [col for col in expected_cols if col in df.columns]
df = df[available_cols]

df.fillna("", inplace=True)

# ---------------- FEATURE ENGINEERING ----------------
# Build features string dynamically from available columns
feature_cols = [col for col in ["Cuisine", "Location", "Service Quality", "Ambience Score"] if col in df.columns]
df["features"] = df[feature_cols].astype(str).agg(" ".join, axis=1)

# ---------------- ML MODEL ----------------
vectorizer = TfidfVectorizer(stop_words="english")
feature_matrix = vectorizer.fit_transform(df["features"])
similarity_matrix = cosine_similarity(feature_matrix)

# ---------------- API ROUTES ----------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Restaurant Recommendation API Running"})

@app.route("/restaurants", methods=["GET"])
def get_restaurants():
    return jsonify(df["Name"].tolist())

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()
    name = data.get("name")

    if name not in df["Name"].values:
        return jsonify({"error": "Restaurant not found"}), 404

    index = df[df["Name"] == name].index[0]

    scores = list(enumerate(similarity_matrix[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]

    recommendations = df.iloc[[i[0] for i in scores]]

    return jsonify(recommendations.to_dict(orient="records"))

# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)