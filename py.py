# ==============================
#   اختبار شامل لبايثون
# ==============================

import random
import math
from datetime import datetime


# 1) المتغيرات والطباعة
def test_basics():
    print("=" * 40)
    print("1) الأساسيات")
    print("=" * 40)
    name = "Ahmed"
    age = 25
    print(f"Name: {name}, Age: {age}")
    print("Next year age will be:", age + 1)


# 2) القوائم والحلقات
def test_lists():
    print("\n" + "=" * 40)
    print("2) القوائم والحلقات")
    print("=" * 40)
    numbers = [random.randint(1, 100) for _ in range(10)]
    print("Random numbers:", numbers)
    print("Max:", max(numbers))
    print("Min:", min(numbers))
    print("Sum:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))
    print("Sorted:", sorted(numbers))
    print("Even numbers:", [n for n in numbers if n % 2 == 0])


# 3) الدوال الرياضية
def test_math():
    print("\n" + "=" * 40)
    print("3) الرياضيات")
    print("=" * 40)
    print("Square root of 144:", math.sqrt(144))
    print("Pi:", round(math.pi, 4))
    print("5 factorial:", math.factorial(5))

    # أعداد أولية من 1 لـ 30
    primes = []
    for n in range(2, 31):
        if all(n % i != 0 for i in range(2, int(math.sqrt(n)) + 1)):
            primes.append(n)
    print("Primes up to 30:", primes)


# 4) الكلاسات
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited {amount}. Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Not enough money!")
        self.balance -= amount
        print(f"{self.owner} withdrew {amount}. Balance: {self.balance}")


def test_classes():
    print("\n" + "=" * 40)
    print("4) الكلاسات ومعالجة الأخطاء")
    print("=" * 40)
    account = BankAccount("Ahmed", 100)
    account.deposit(50)
    account.withdraw(30)
    try:
        account.withdraw(1000)
    except ValueError as e:
        print("Error caught:", e)


# 5) القواميس
def test_dict():
    print("\n" + "=" * 40)
    print("5) القواميس")
    print("=" * 40)
    student = {"name": "Sara", "grades": [90, 85, 77, 95]}
    avg = sum(student["grades"]) / len(student["grades"])
    print(f"{student['name']}'s average grade: {avg:.2f}")

    word_count = {}
    text = "python is fun and python is powerful"
    for word in text.split():
        word_count[word] = word_count.get(word, 0) + 1
    print("Word count:", word_count)


# 6) فيبوناتشي
def fibonacci(n):
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


def test_fibonacci():
    print("\n" + "=" * 40)
    print("6) متتالية فيبوناتشي")
    print("=" * 40)
    print(fibonacci(15))


# 7) الوقت والتاريخ
def test_datetime():
    print("\n" + "=" * 40)
    print("7) التاريخ والوقت")
    print("=" * 40)
    now = datetime.now()
    print("Now:", now.strftime("%Y-%m-%d %H:%M:%S"))


# تشغيل كل الاختبارات
if __name__ == "__main__":
    test_basics()
    test_lists()
    test_math()
    test_classes()
    test_dict()
    test_fibonacci()
    test_datetime()
    print("\n✅ كل الاختبارات اشتغلت بنجاح!")