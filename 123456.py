apple = int(input("Кол-во яблок: "))

children = int(input("Кол-во учеников: "))

answer_1 = apple // children
answer_2 = apple % children

print(f"Каждому школьнику достанется: {answer_1} яблок")
print(f"В корзине останется: {answer_2} яблок")