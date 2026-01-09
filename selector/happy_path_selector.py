def extract_happy_path(feature_file):
    happy = []
    capture = False

    with open(feature_file, "r") as f:
        for line in f:
            line = line.rstrip()

            if line.startswith("Scenario:"):
                if "Successful login" in line:
                    capture = True
                    happy.append(line)
                else:
                    capture = False
            elif capture and line:
                happy.append(line)

    return happy


if __name__ == "__main__":
    happy_path = extract_happy_path("features/login.feature")

    print("✅ Selected Happy Path Scenario:\n")
    for line in happy_path:
        print(line)
