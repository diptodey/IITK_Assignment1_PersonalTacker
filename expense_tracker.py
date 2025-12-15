import os
import sys
from typing import Any
from datetime import datetime
import cmd
import csv


class MyShell(cmd.Cmd):
    intro = "Welcome to Expense Tracker. Type help or ? to list commands.\n"
    prompt = "(myshell) "
    list_of_expenses: list[dict[str, str | float]] = []

    def __init__(self, completekey="tab", stdin=None, stdout=None, filename=None):
        super().__init__(completekey, stdin, stdout)
        if filename:
            self.load_expenses(filename)

    def do_greet(self, line):
        pass
        # filename = line.rstrip()
        # print(f"... Loading Expenses from file {filename}")

    def do_exit(self, arg):
        "Exit the shell."
        print("Goodbye!")
        return True  # Returning True exits the shell

    def do_set_and_track_budget(self, line):
        """Tracks the monthy bugget with a reference budget"""
        print("Enter the budget amount")
        try:
            my_budget = float(sys.stdin.readline().rstrip())
        except ValueError:
            print(f"Could Not set budget need int or float value got {my_budget}")
            return
        self.track_budget(my_budget)

    def track_budget(self, my_budget: float):
        """
        o Compare the total with the user’s monthly budget
        o If the total expenses exceed the budget, display a warning (Example:
          You have exceeded your budget!)
        o If the expenses are within the budget, display the remaining balanc
        """
        my_spend = 0
        for count, item in enumerate(self.list_of_expenses):
            my_spend += float(item["amount"])

        if my_budget >= my_spend:
            print(f"Remaining Budget for this month {my_budget - my_spend}")
        else:
            print("You have exceeded your budget")

    def do_add_expense(self, line):
        """
        o The date of the expense in the format YYYY-MM-DD
        o The category of the expense, such as Food or Travel
        o The amount spent
        o A brief description of the expense
        Store the expense in a list as a dictionary, where each dictionary includes the
        date, category, amount, and description as key-value pairs
        Example:
            {
                'date': '2024-09-18',
                'category': 'Food',
                'amount': 15.50,
                'description':'Lunch with friends'
            }
        """
        print("Enter Date in YYYY-MM-DD")
        date = sys.stdin.readline().rstrip()
        print("Enter Expense Category")
        category = sys.stdin.readline().rstrip()
        print("Enter Expense Amount")
        amount = sys.stdin.readline().rstrip()
        print("Enter Expense Description")
        description = sys.stdin.readline().rstrip()

        try:
            amount_f = float(amount)
        except ValueError:
            print(f"Cannot add Entry where amount is not a number -{amount}")
            return

        self.list_of_expenses.append(
            {
                "date": date,
                "category": category,
                "amount": amount_f,
                "description": description,
            }
        )

    def do_view_expenses(self, line):
        """Display all the expenses"""

        for count, item in enumerate(self.list_of_expenses):

            try:
                datetime.strptime(item["date"], "%Y-%m-%d")
            except ValueError:
                # Skipping Entry as Date is not in right format
                print(
                    f"Entry:{count} Skip Entry as Date :{item['date']} not in YYYY-MM-DD format"
                )
                continue

            if not item["category"]:
                print(f"Entry:{count} Skip Entry ad category is empty")
                continue

            if not item["description"]:
                print(f"Entry:{count} Skip Entry ad description is empty")
                continue

            try:
                amount_f = float(item["amount"])
            except ValueError:
                print(
                    f"Entry:{count} Skip Entry Amount must be a number but got {item['amount']}"
                )
                continue

            print(
                f"Entry:{count} Date: {item['date']} Category: {item['category']} Amount: {item['amount']} Desc: {item['description']}"
            )

    def do_save_expenses(self, line: str):
        """Save all expenses to csv file

        Args:
            line (str | None): File to save expenses to

        """
        print("Enter csv file to save the expenses")
        filename = sys.stdin.readline().rstrip()
        if not filename:
            print(f"Nothing to do as filename not specified to save")
            return

        if not self.list_of_expenses:
            print(f"Empty Expenses nothing to sve")
            return

        fieldnames = self.list_of_expenses[0].keys()

        with open(filename, "w", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.list_of_expenses)

    def load_expenses(self, filename):
        print(f"... Loading Expense from {filename}")
        self.list_of_expenses = []
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.list_of_expenses.append(row)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        filename = sys.argv[1]
    elif len(sys.argv) == 1:
        filename = None
    else:
        print("Incorrect Call max one arg csv filename")

    if not os.path.exists(filename):
        print(f"Csv file {filename} doesnot exisit, Quitting")
    else:
        MyShell(filename=filename).cmdloop()
