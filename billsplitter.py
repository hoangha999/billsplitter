# write your code here
import random

number_of_friends = int(input("Enter the number of friends joining (including you): "))

list_of_friends = {}
if number_of_friends <= 0:
    print("No one is joining for the party")
    exit()

print("Enter the name of every friend (including you), each on a new line")



for i in range(number_of_friends):
    name = input(' ').strip()
    list_of_friends[name] = []

total_bill = int(input("Enter the total bill value:"))



lucky_feature = input('Do you want to use the "Who is Lucky?" feature? Write Yes/No: ')
if lucky_feature == 'Yes':
    a = random.choice(list(list_of_friends.keys()))
    print(f'{a} is the lucky one!')
    split_amount = round(total_bill / (number_of_friends - 1), 2)
    for name in list_of_friends:
        list_of_friends[name] = 0  if name == a else split_amount
    print(list_of_friends)
else:
    print("No one is going to be lucky")
    split_bill = round(total_bill / number_of_friends, 2)
    list_of_friends = {name: split_bill for name in list_of_friends}
    print(list_of_friends)