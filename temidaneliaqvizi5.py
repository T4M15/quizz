class Ticket:
    def __init__(self, film_name, price, amount, language="Geo"):
        self.film_name = film_name
        self.price = price
        self.amount = amount
        self.language = language

    def __str__(self):
        print(f"film name is {self.film_name}")

    def __lt__(self, other):
        if self.amount.__lt__(other):
            print("first film has more amount of tickets ")

    def __gt__(self, other):
        if self.amount.__gt__(other):
            print("second film has more amount of tickets")

    def __eq__(self, other):
        if self.amount.__eq__(other):
            print("they both have same amount")


result1 = Ticket("scream 7 ", 14, 150)
result2 = Ticket("scream 6 ", 12, 120)
print(result2.amount, result1.amount, result1.__str__())

if result1.amount > result2.amount:
    print(f"{result1.film_name} ზე უფრო მეტი ბილეთია დარჩენილი ვიდრე {result2.film_name}")
elif result1.amount < result2.amount:
    print(f"{result2.film_name} ზე უფრო მეტი ბილეთია დარჩენილი ვიდრე {result1.film_name}")
else:
    print("რაოდენობა თანაბარია")


class User:
    def __init__(self, username, balance):
        self.username = username
        self.balance = balance

    def __str__(self):
        print(f"მყიდველის სახელია {self.username}  ბალანსზე არსებული თანხა არის {self.balance} ")

    def depostit(self, money):
        self.money = money
        return self.money + self.balance



    def buy_ticket(self, ticket, amount):
        total_price = ticket.price * amount
        if total_price <= self.balance and ticket.amount >= amount:
            self.balance -= total_price
            ticket.amount -= amount
            print(f"თქვენ შეისყიდეთ {amount} ბილეთი")
        else:
            print("შესყიდვა ვერ განხორციელდა")

result = User