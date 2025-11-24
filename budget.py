necessities = {}
disposables = {}
budget = int(input("How much do you plan to spend this month? "))


while budget >= 0:
   item = input("State an item you have spent your income on? ")
   expense = int(input("How much did you spend? "))
   date = input("When? ")
   disposable = input("Was it a necessity (Y/N)? ")
   if disposable.upper() == "Y":
       necessities[item] = expense, date
       budget -= expense
   else:
       disposables[item] = expense, date
       budget -= expense
   finish = input("Is that all? ")
   if finish.upper() == "Y":
       print(f"Remaining budget: {budget}")
       break
else:
   print("You have went overbudget!")


with open("Account.txt", "a") as account:
   account.write("Necessities: \n")
   for item, (expense, date) in necessities.items():
       account.write(f"{item}: {expense} on {date}\n")
   account.write("\nDisposables: \n")
   for item, (expense, date) in disposables.items():
       account.write(f"{item}: {expense} on {date}\n")


   account.write(f"\nTotal budget remaining: {budget}")