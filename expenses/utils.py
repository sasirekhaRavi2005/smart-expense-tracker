def predict_category(description):
    keywords = {
        "pizza": "Food",
        "burger": "Food",
        "uber": "Travel",
        "bus": "Travel",
        "movie": "Entertainment",
        "mall": "Shopping"
    }

    description = description.lower()

    for key, value in keywords.items():
        if key in description:
            return value

    return "Other"