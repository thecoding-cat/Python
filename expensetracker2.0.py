import os
import json
import rich
from rich import print
from rich.panel import Panel
from rich.table import Table

def clrscr():
    if os.name=="nt":
        os.system("cls")
    else:
        os.system("clear")

def endfun():
    print("Press [bold]Enter[/bold] to continue")
    input()
    clrscr()

if os.path.exists("data.json"):
    with open ("data.json","r") as f:
        expense=json.load(f)
else:
    expense=[]

while True:
    print(Panel.fit("[bold cyan]Expense Tracker[/bold cyan]",border_style="yellow"))
    
    table=Table()

    table.add_column("Key")
    table.add_column("Operation")

    table.add_row("1.","Add Expense")
    table.add_row("2.","View Expenses")
    table.add_row("3.","Delete Expense")
    table.add_row("4.","Exit Expense Tracker")

    print(table)
    
    choice=int(input("Enter key: "))

    if choice==4:
        print("Press [bold]Enter[/bold] to exit")
        input()
        break

    elif choice==1:
        name=input("Enter expense: ")
        amount=int(input("Enter amount spent: "))

        record={
            "name":name,
            "amount":amount
        }

        expense.append(record)

        with open ("data.json","w") as f:
            json.dump(expense,f,indent=4)
        
        print("[green]Added[/green]")
        endfun()

    elif choice==2:
        for i,x in enumerate(expense,start=1):
            print(f"[bold white]{i}[/bold white]. {x['name']} - [white]{x['amount']}[/white]")
        endfun()
    
    elif choice==3:
        for i,x in enumerate(expense,start=1):
            print(f"[bold white]{i}[/bold white]. {x['name']} - [white]{x['amount']}[/white]")
        del_id=int(input("Enter expense to delete: "))
        if 1<=del_id<=len(expense):
            expense.pop(del_id-1)
            with open("data.json","w") as f:
                json.dump(expense,f,indent=4)
            print("[green]Deleted[/green]")
        else:
            print("[red]Invalid input[/red]")
        endfun()
    
    else:
        print("[red]Invalid input[/red]")
        endfun()
