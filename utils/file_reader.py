from config.settings import DATA_FILE

def read_form_data():
    users = []

    with open(DATA_FILE, "r") as f:
        lines = f.read().splitlines()

    headers = lines[0].split(",")

    for line in lines[1:]:
        if line.strip() == "":
            continue 
        values = line.split(",")
        user = dict(zip(headers, values))
        users.append(user)


    print(f" Total {len(users)} users loaded from file!")
    return users
