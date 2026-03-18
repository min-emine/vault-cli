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

def main():
    parser = argparse.ArgumentParser(description="VaultCLI: Minimalist Görev Yöneticisi")
    subparsers = parser.add_subparsers(dest="command")

    # 'add' komutu
    add_parser = subparsers.add_parser("add", help="Yeni görev ekler")
    add_parser.add_argument("content", help="Görev içeriği")
    add_parser.add_argument("--priority", "-p", choices=["Low", "Medium", "High"], default="Medium")

    # 'list' komutu
    subparsers.add_parser("list", help="Tüm görevleri listeler")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.content, args.priority)
    elif args.command == "list":
        list_tasks()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()