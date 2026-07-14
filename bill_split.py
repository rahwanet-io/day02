bill_total=2000
people=5
print(bill_total)
print(people)
def split_bill(total, people, tip_rate=0.10):
    tip = total * tip_rate 
    total_with_tip = total + tip
    amount_per_person = total_with_tip / people
    return amount_per_person

amount_per_person = split_bill(bill_total, people)
print(amount_per_person)
friends = ["kibra", "mahder", "meron", "abel", "dawit"]
for friend in friends:
    print(friend, "pays", amount_per_person, "birr")