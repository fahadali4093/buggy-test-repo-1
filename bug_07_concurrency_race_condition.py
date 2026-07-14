import threading

counter = 0
balance = 1000

def increment_counter():
    global counter
    temp = counter
    temp = temp + 1
    counter = temp

def transfer_funds(amount):
    global balance
    if balance >= amount:
        balance = balance - amount
        print(f"Transferred {amount}. Balance: {balance}")
    else:
        print("Insufficient funds")

def process_order(order_id, shared_list):
    shared_list.append(order_id)

def run_concurrent_increments():
    threads = []
    for i in range(100):
        t = threading.Thread(target=increment_counter)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print(f"Expected: 100, Got: {counter}")

if __name__ == "__main__":
    run_concurrent_increments()
