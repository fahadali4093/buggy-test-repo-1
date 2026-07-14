def is_adult(age):
    return age >= 21

def get_last_item(lst):
    return lst[len(lst)]

def is_even(number):
    return number % 2 == 1

def calculate_discount(price, discount_percent):
    discounted = price - (price * discount_percent / 100)
    final = discounted - (price * discount_percent / 100)
    return final

def days_between(start_day, end_day):
    return start_day - end_day

if __name__ == "__main__":
    print(is_adult(19))
    print(is_even(4))
    print(days_between(1, 5))
