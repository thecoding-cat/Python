from rich.panel import Panel
from rich import print
from rich.table import Table

def result(x):
    print(Panel.fit(x,title="[cyan]Result[/cyan]",border_style="magenta"))
    print("Press [bold]Enter[/bold] to continue")
    input()

while True:

    table=Table()

    print("\n")

    print(Panel.fit("[bold cyan]CALCULATOR[/bold cyan]", border_style="green"))

    table.add_column("Key")
    table.add_column("Operation")

    table.add_row("1","Addition")
    table.add_row("2","Subtraction")
    table.add_row("3","Multiplication")
    table.add_row("4","Division")
    table.add_row("5","Exit Calculator")

    print(table)

    try:
        choice=int(input("Enter operation which you want to perform: "))
    except ValueError:
        print("[red]Invalid input[/red]")
        continue

    if choice==5:
        print("Exiting calculator")
        break

    elif choice in [1,2,3,4]:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("[red]Please enter valid numbers[/red]")
            continue

        if choice==1:
            result(f"{a} + {b} =[green] {a+b} [/green]")
        elif choice==2:
            result(f"{a} - {b} =[green] {a-b} [/green]")
        elif choice==3:
            result(f"{a} x {b} =[green] {a*b} [/green]")
        elif choice==4:
            if b==0:
                print("[red]Invalid[/red]")
            else:
                result(f"{a} / {b} =[green] {a/b} [/green]")
    else:
        print("[red]Invalid input[/red]")
    