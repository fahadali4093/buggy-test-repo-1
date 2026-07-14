def calculate_total(price, tax):
    return price + tax

def repeat_message(message, times):
    result = ""
    for i in range(times):
        result += message
    return result

def format_price(amount, currency):
    return "Price: " + amount + " " + currency

def sum_values(values):
    total = 0
    for v in values:
        total = total + v
    return total

if __name__ == "__main__":
    print(calculate_total(100, "20"))
    print(format_price(9.99, "GBP"))
