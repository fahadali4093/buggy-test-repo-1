def get_username(user_input):
    return user_input.strip().lower()

def process_user(user):
    print("Processing:", user["name"])
    print("Email:", user["email"].upper())

def get_first_item(data):
    return data[0]

def send_notification(message, recipient):
    email = recipient.address.strip()
    print(f"Sending to {email}: {message}")

def get_length(text):
    return len(text.split())

if __name__ == "__main__":
    process_user(None)
