ALLOWED_ACTIONS = [
    "login",
    "redirected",
    "error",
    "enters",
    "displayed"
]

def validate_scenarios(feature_file: str) -> bool:
    with open(feature_file, "r") as f:
        content = f.read().lower()

    for action in ALLOWED_ACTIONS:
        if action in content:
            return True

    return False


if __name__ == "__main__":
    feature_path = "features/login.feature"

    if validate_scenarios(feature_path):
        print("✅ Scenario validation passed")
    else:
        print("❌ Scenario validation failed")
        exit(1)
