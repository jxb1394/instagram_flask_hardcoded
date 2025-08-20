from datetime import datetime
from flask import Flask, render_template, abort, url_for

app = Flask(__name__)

# ------------------------
# Hardcoded in-memory data
# ------------------------
stories = [
    {"username": "jayrealistt", "avatar": "img/id1.png", "story_img": "img/story1.jpg"},
    {"username": "txb_bands", "avatar": "img/avatar2.png", "story_img": "img/story2.jpg"},
    {"username": "sharnmillian", "avatar": "img/avatar3.png", "story_img": "img/story3.jpg"},
    {"username": "joenansh", "avatar": "img/avatar3.png", "story_img": "img/story3.jpg"}
]

USERS = {
    1: {
        "id": 1,
        "username": "jayrealistt",
        "name": "Jessiah",
        "avatar": "/static/img/id1.png",
        "bio": "Personal blog",
        "followers": 340,
        "following": 189,
    },
    2: {
        "id": 2,
        "username": "sharnmillian",
        "name": "Bree Chen",
        "avatar": "/static/img/avatar_bree.jpg",
        "bio": "Product designer. I make boxes with rounded corners.",
        "followers": 812,
        "following": 410,
    },
    3: {
        "id": 3,
        "username": "txb_bands",
        "name": "Tay",
        "avatar": "/static/img/avatar_cas.jpg",
        "bio": "Shout me",
        "followers": 127,
        "following": 95,
    },
}

def user_by_username(username):
    for u in USERS.values():
        if u["username"].lower() == username.lower():
            return u
    return None

POSTS = [
    {
        "id": 1,
        "user_id": 1,
        "image": "/static/img/post_1.png",
        "caption": "The grind don't stop !",
        "created_at": datetime(2025, 8, 13, 18, 5),
        "likes": 168,
        "comments": [
            {"user_id": 2, "text": "Come on ypu know the vibes", "created_at": datetime(2025, 8, 7, 19, 2)},
            {"user_id": 3, "text": "Puregym?", "created_at": datetime(2025, 8, 7, 19, 12)},
        ],
    },
    {
        "id": 2,
        "user_id": 2,
        "image": "/static/img/post_2.jpg",
        "caption": "Emorates Stadium!",
        "created_at": datetime(2025, 8, 9, 10, 44),
        "likes": 239,
        "comments": [
            {"user_id": 1, "text": "Love this flow!", "created_at": datetime(2025, 8, 9, 11, 1)},
        ],
    },
    {
        "id": 3,
        "user_id": 3,
        "image": "/static/img/post_3.png",
        "caption": "Emirates Stadium!",
        "created_at": datetime(2025, 8, 12, 9, 1),
        "likes": 92,
        "comments": [{"user_id": 1, "text": "COYG!!", "created_at": datetime(2025, 8, 13, 11, 1)}],
    },
    {
        "id": 4,
        "user_id": 1,
        "image": "/static/img/post_4.jpg",
        "caption": "Cappuccino art practice ☕️",
        "created_at": datetime(2025, 8, 12, 8, 30),
        "likes": 121,
        "comments": [
            {"user_id": 2, "text": "Barista mode unlocked.", "created_at": datetime(2025, 8, 12, 9, 5)},
            {"user_id": 3, "text": "Looks perfect!", "created_at": datetime(2025, 8, 12, 9, 20)},
        ],
    },
]

# Pre-compute a profile "posts" map for convenience
POSTS_BY_USER = {}
for p in POSTS:
    POSTS_BY_USER.setdefault(p["user_id"], []).append(p)
for plist in POSTS_BY_USER.values():
    plist.sort(key=lambda p: p["created_at"], reverse=True)

def serialize_time(dt):
    return dt.strftime("%Y-%m-%d %H:%M")

# ------------------------
# Routes (no auth)
# ------------------------
@app.route("/")
def feed():
    # Sort newest first
    posts = sorted(POSTS, key=lambda p: p["created_at"], reverse=True)
    # Expand users for template convenience
    expanded = []
    for p in posts:
        author = USERS.get(p["user_id"])
        expanded.append({
            **p,
            "author": author,
            "created_at_str": serialize_time(p["created_at"]),
            "comments_expanded": [
                {**c, "author": USERS.get(c["user_id"]), "created_at_str": serialize_time(c["created_at"])}
                for c in p["comments"]
            ],
        })
    return render_template("feed.html", posts=expanded, stories=stories)

@app.route("/u/<username>")
def profile(username):
    u = user_by_username(username)
    if not u:
        abort(404)
    posts = [
        {
            **p,
            "author": u,
            "created_at_str": serialize_time(p["created_at"]),
            "comments_expanded": [
                {**c, "author": USERS.get(c["user_id"]), "created_at_str": serialize_time(c["created_at"])}
                for c in p["comments"]
            ],
        }
        for p in POSTS_BY_USER.get(u["id"], [])
    ]
    return render_template("profile.html", user=u, posts=posts)

@app.route("/post/<int:post_id>")
def post_detail(post_id):
    p = next((p for p in POSTS if p["id"] == post_id), None)
    if not p:
        abort(404)
    author = USERS.get(p["user_id"])
    post = {
        **p,
        "author": author,
        "created_at_str": serialize_time(p["created_at"]),
        "comments_expanded": [
            {**c, "author": USERS.get(c["user_id"]), "created_at_str": serialize_time(c["created_at"])}
            for c in p["comments"]
        ],
    }
    return render_template("post_detail.html", post=post)

@app.route('/blocked')
def blocked():
    return render_template('blocked.html')

# -------------
# Run
# -------------
if __name__ == "__main__":
    app.run(debug=True)
