def read_config(filepath):
    f = open(filepath, "r")
    data = f.read()
    f.close()
    return data

def write_log(message, logfile="app.log"):
    f = open(logfile, "a")
    f.write(message + "\n")
    f.close()

def connect_database(host, port):
    import socket
    s = socket.create_connection((host, port))
    return s

def parse_json_file(path):
    import json
    with open(path) as f:
        return json.load(f)

if __name__ == "__main__":
    data = read_config("settings.json")
    print(data)
