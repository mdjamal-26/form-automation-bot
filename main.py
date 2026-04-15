import os
from config.settings import LOG_FILE
from utils.file_reader import read_form_data
from driver.browser import get_driver
from forms.form_filler import fill_form

# Logs folder banana
os.makedirs("logs", exist_ok=True)

def main():
    # Data padhna
    users = read_form_data()

    # Browser start karna
    driver = get_driver()

    results = []

    for i, user in enumerate(users, start=1):
        print(f"\n [{i}/{len(users)}] Form fill ho raha hai: {user['first_name']} {user['last_name']}")

        try:
            fill_form(driver, user)
            msg = f"Form {i} - {user['first_name']} {user['last_name']} -  STATUS SUCCESS"
            print(msg)

        except Exception as e:
            msg = f"Form {i} - {user['first_name']} {user['last_name']} -  STATUS FAILED: {e}"
            print(msg)

        results.append(msg)

    # Browser band karna
    driver.quit()
    print("\n Browser closed!")

    # Results save karna
    with open(LOG_FILE, "a") as f:
        f.write("\n".join(results))

    print(f"Results saved in: {LOG_FILE}")




if __name__ == "__main__":
    main()