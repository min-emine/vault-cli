import argparse
from storage import load_tasks, save_tasks
from models import Task
from rich.console import Console
from rich.table import Table

console = Console()

def add_task(content, priority):
    tasks = load_tasks()
    new_task = Task(content=content, priority=priority)
    tasks.append(new_task)
    save_tasks(tasks)
    console.print(f"[bold green]✔[/bold green] Görev başarıyla eklendi: {content}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        console.print("[yellow]Henüz hiç görev eklenmemiş.[/yellow]")
        return

    table = Table(title="📋 VaultCLI Görev Listesi")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Görev", style="white")
    table.add_column("Öncelik", style="magenta")
    table.add_column("Durum", style="green")

    for t in tasks:
        status = "✅" if t.is_done else "❌"
        table.add_row(t.id, t.content, t.priority, status)

    console.print(table)

def complete_task(task_id):
    tasks = load_tasks()
    found = False
    for t in tasks:
        if t.id == task_id:
            t.is_done = True
            found = True
            break
    
    if found:
        save_tasks(tasks)
        console.print(f"[bold green]✔[/bold green] Görev tamamlandı! (ID: {task_id})")
    else:
        console.print(f"[bold red]✘[/bold red] Hata: {task_id} ID'li görev bulunamadı.")

def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t.id != task_id]
    
    if len(new_tasks) < len(tasks):
        save_tasks(new_tasks)
        console.print(f"[bold blue]🗑[/bold blue] Görev silindi! (ID: {task_id})")
    else:
        console.print(f"[bold red]✘[/bold red] Hata: {task_id} ID'li görev bulunamadı.")

def main():
    parser = argparse.ArgumentParser(description="VaultCLI")
    subparsers = parser.add_subparsers(dest="command")

    add_p = subparsers.add_parser("add")
    add_p.add_argument("content")
    add_p.add_argument("--priority", "-p", choices=["Low", "Medium", "High"], default="Medium")

    subparsers.add_parser("list")

    comp_p = subparsers.add_parser("complete")
    comp_p.add_argument("id")

    del_p = subparsers.add_parser("delete")
    del_p.add_argument("id")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.content, args.priority)
    elif args.command == "list":
        list_tasks()
    elif args.command == "complete":
        complete_task(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()