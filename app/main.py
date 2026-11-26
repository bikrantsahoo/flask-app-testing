from flask import Flask, jsonify
import requests

app = Flask(__name__)

GITHUB_API = "https://api.github.com/users"


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/<username>", methods=["GET"])
def get_user_gists(username):
    try:
        response = requests.get(
            f"{GITHUB_API}/{username}/gists",
            timeout=5
        )

        if response.status_code == 404:
            return jsonify({"error": "GitHub user not found"}), 404

        response.raise_for_status()

        gists = response.json()

        result = [
            {
                "id": gist["id"],
                "description": gist.get("description"),
                "html_url": gist["html_url"],
                "files": list(gist["files"].keys())
            }
            for gist in gists
        ]

        return jsonify({
            "username": username,
            "total_gists": len(result),
            "gists": result
        }), 200

    except requests.exceptions.Timeout:
        return jsonify({"error": "GitHub API request timed out"}), 504

    except requests.exceptions.RequestException:
        return jsonify({"error": "GitHub API unavailable"}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
