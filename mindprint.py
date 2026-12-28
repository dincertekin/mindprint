#!/usr/bin/python3
from pyfiglet import Figlet
from rich import print as rprint
from rich.console import Console
from rich.panel import Panel
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.prompt import Prompt
from rich.table import Table
import argparse
import random
import threading
import queue

console = Console()

ACCENT = "#2563eb"       # brand blue
ACCENT_SOFT = "#3b82f6"  # lighter blue for hints


# Password Generation Algorithm
def generate_passwords(first_name, last_name, age, keywords, colors, pets, hobbies, min_length, max_length, num_passwords, result_queue):
    passwords = set()
    base_components = [first_name, last_name, str(age)] + keywords + colors + pets + hobbies
    base_components = [c.strip() for c in base_components if c.strip()]

    # Each password joins 1 to 4 components. Some inputs can't make enough unique
    # passwords in the length range, so stop after a fixed number of attempts.
    attempts = 0
    max_attempts = num_passwords * 1000
    while base_components and len(passwords) < num_passwords and attempts < max_attempts:
        attempts += 1
        password = ''.join(random.choices(base_components, k=random.randint(1, 4)))

        if min_length <= len(password) <= max_length:
            passwords.add(password)

    for password in passwords:
        result_queue.put(password)


def banner():
    f = Figlet(font='slant')
    art = f.renderText('mindprint').rstrip('\n')
    width = max((len(line) for line in art.splitlines()), default=0)
    rprint(f"[bold {ACCENT}]{art}[/bold {ACCENT}]")
    rprint(f"[dim]{'Password intelligence · github.com/dincertekin/mindprint'.center(width)}[/dim]\n")


def ask(label, hint=None, default=None):
    prompt = f"[bold]{label}[/bold]"
    if hint:
        prompt += f" [{ACCENT_SOFT}]{hint}[/{ACCENT_SOFT}]"
    return Prompt.ask(prompt, default=default) if default is not None else Prompt.ask(prompt)


def ask_list(label):
    raw = ask(label, hint="(comma separated)")
    return [item.strip() for item in raw.split(',') if item.strip()]


def profile_panel(first_name, last_name, age, keywords, colors, pets, hobbies):
    def fmt(values):
        return f"[white]{', '.join(values)}[/white]" if values else "[dim]—[/dim]"

    table = Table.grid(padding=(0, 2))
    table.add_column(justify="right", style=ACCENT_SOFT, no_wrap=True)
    table.add_column()
    table.add_row("Name", f"[white]{(first_name + ' ' + last_name).strip() or '—'}[/white]")
    table.add_row("Age", f"[white]{age}[/white]")
    table.add_row("Keywords", fmt(keywords))
    table.add_row("Colors", fmt(colors))
    table.add_row("Pets", fmt(pets))
    table.add_row("Hobbies", fmt(hobbies))
    rprint(Panel(table, title="[bold]Profile[/bold]", border_style=ACCENT, expand=False))


def preview_table(passwords, limit=8):
    table = Table(title="Sample passwords", title_style=f"bold {ACCENT}", border_style="dim", header_style=ACCENT_SOFT)
    table.add_column("#", justify="right", style="dim", no_wrap=True)
    table.add_column("Password", style="white")
    for i, password in enumerate(passwords[:limit], start=1):
        table.add_row(str(i), password)
    if len(passwords) > limit:
        table.add_row("[dim]…[/dim]", f"[dim]+{len(passwords) - limit} more[/dim]")
    rprint(table)


def main():
    parser = argparse.ArgumentParser(
        prog='mindprint',
        description='A password generator tool based on user information.',
        epilog='For more info, visit: github.com/dincertekin/mindprint'
    )

    parser.add_argument('-a', '--min', type=int, default=6, help='Minimum password length')
    parser.add_argument('-z', '--max', type=int, default=12, help='Maximum password length')
    parser.add_argument('-l', '--limit', type=int, default=100, help='Number of passwords to generate')
    args = parser.parse_args()

    banner()

    first_name = ask("First Name")
    last_name = ask("Last Name")

    while True:
        age_input = ask("Age", default="18")
        if age_input.isdigit() and int(age_input) >= 0:
            age = age_input
            break
        rprint("[red]Please enter a valid age (0 or positive number).[/red]")

    keywords = ask_list("Important Keywords")
    colors = ask_list("Favorite Colors")
    pets = ask_list("Pet Names")
    hobbies = ask_list("Hobbies/Interests")

    console.print()
    profile_panel(first_name, last_name, age, keywords, colors, pets, hobbies)

    result_queue = queue.Queue()
    password_thread = threading.Thread(target=generate_passwords, args=(first_name, last_name, age, keywords, colors, pets, hobbies, args.min, args.max, args.limit, result_queue))

    with Progress(
        SpinnerColumn(style=ACCENT),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(complete_style=ACCENT, finished_style=ACCENT),
        TimeElapsedColumn(),
        console=console,
        transient=True,
    ) as progress:
        progress.add_task(f"[bold {ACCENT}]Generating passwords…", total=None)
        password_thread.start()
        password_thread.join()

    result = []
    while not result_queue.empty():
        result.append(result_queue.get())

    with open("passwords.lst", "w") as f:
        for password in result:
            f.write(f"{password}\n")

    console.print()
    preview_table(result)

    summary = (
        f"[bold {ACCENT}]{len(result)}[/bold {ACCENT}] passwords  "
        f"[dim]·[/dim]  length [white]{args.min}–{args.max}[/white]  "
        f"[dim]·[/dim]  saved to [white]passwords.lst[/white]"
    )
    rprint(Panel(summary, border_style=ACCENT, expand=False))

    if len(result) < args.limit:
        rprint(f"[yellow]Only {len(result)} of {args.limit} fit between {args.min} and {args.max} characters. "
               f"Add more details or widen the length range for more.[/yellow]")


if __name__ == "__main__":
    main()
