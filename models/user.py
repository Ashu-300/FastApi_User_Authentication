from bson import ObjectId

def user_helper(user) -> dict:
    """Convert MongoDB document to Python dict."""
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"]
    }
