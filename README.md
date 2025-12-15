# Personal Expense Tracker

Personal Expense Tracker is a python script which 
allows users to log daily expenses, categorize them, and track spending against a monthly budget. The tracker should also be able to save and load expenses from a file for future reference.

## How to run

### No previous History

Run fresh without any loading previous expenses
This is usually how you will run for the first time

```bash
python3 expense_tracker.py 
```

### Load from emory previous stored expenses
If there is already a csv file that has previous stored expenses e.x myexpense.csv

```bash
python3 expense_tracker.py myexpense.csv
```


## Interactive Menu Commands

### Adding a new expense
Example
``` bash
(myshell) add_expense
Enter Date in YYYY-MM-DD
2020-10-10
Enter Expense Category
Travel
Enter Expense Amount
13
Enter Expense Description
Misc
```

### Exit the program
```bash
(myshell) exit
```

### Help
```bash
Documented commands (type help <topic>):
========================================
add_expense  exit  help  save_expenses  set_and_track_budget  view_expenses
```

### Saving Expenses 
``` bash
(myshell) save_expenses
Enter csv file to save the expenses
myexpense.csv
```

### Set and track with a budget
``` bash
(myshell) set_and_track_budget
Enter the budget amount
10
You have exceeded your budget
```


### Viewing Expenses

``` bash
(myshell) view_expenses
Entry:0 Date: 2020-10-10 Category: Travel Amount: 13.0 Desc: Misc
```



## Limitations

Script only checks for valid YYYY-MM-DD during input of expenses.
Assumption is the user is always inputting the same month expenses