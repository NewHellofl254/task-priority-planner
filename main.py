import json
from datetime import datetime, date


TASKS_FILE = "tasks.json"
DATE_FORMAT = "%d.%m.%Y"
STATUSES = ["Новая", "В работе", "Выполнена"]


def load_tasks():
    """Load tasks from tasks.json."""
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)
            if isinstance(tasks, list):
                return tasks
            print("Файл tasks.json имеет неверный формат. Будет создан новый список задач.")
            return []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Не удалось прочитать tasks.json. Файл поврежден или пуст.")
        return []


def save_tasks(tasks):
    """Save tasks to tasks.json."""
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def input_deadline():
    """Request a date until the user enters it correctly."""
    while True:
        deadline = input("Введите срок выполнения (ДД.ММ.ГГГГ): ").strip()
        try:
            datetime.strptime(deadline, DATE_FORMAT)
            return deadline
        except ValueError:
            print("Ошибка: дата должна быть в формате ДД.ММ.ГГГГ.")


def choose_status():
    """Request a task status from the allowed list."""
    while True:
        print("Выберите статус задачи:")
        for index, status in enumerate(STATUSES, start=1):
            print(f"{index}. {status}")

        choice = input("Введите номер статуса: ").strip()
        if choice.isdigit():
            status_index = int(choice) - 1
            if 0 <= status_index < len(STATUSES):
                return STATUSES[status_index]

        print("Ошибка: выберите статус из списка.")


def add_task(tasks):
    """Add a new task to the list."""
    title = input("Введите название задачи: ").strip()
    while not title:
        print("Ошибка: название задачи не может быть пустым.")
        title = input("Введите название задачи: ").strip()

    description = input("Введите описание задачи: ").strip()
    deadline = input_deadline()
    status = choose_status()

    task = {
        "title": title,
        "description": description,
        "deadline": deadline,
        "status": status,
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Задача успешно добавлена.")


def calculate_priority(deadline):
    """Calculate task priority by deadline."""
    try:
        deadline_date = datetime.strptime(deadline, DATE_FORMAT).date()
    except ValueError:
        return "Некорректная дата"

    days_left = (deadline_date - date.today()).days

    if days_left < 0:
        return "Просрочено"
    if days_left <= 2:
        return "Высокий"
    if days_left <= 7:
        return "Средний"
    return "Низкий"


def sort_tasks_by_deadline(tasks):
    """Sort tasks by deadline."""
    def get_deadline(task):
        try:
            return datetime.strptime(task.get("deadline", ""), DATE_FORMAT)
        except ValueError:
            return datetime.max

    return sorted(tasks, key=get_deadline)


def show_tasks(tasks):
    """Show all tasks sorted by deadline."""
    if not tasks:
        print("Список задач пуст.")
        return

    sorted_tasks = sort_tasks_by_deadline(tasks)
    print("\nСписок задач:")
    for index, task in enumerate(sorted_tasks, start=1):
        priority = calculate_priority(task.get("deadline", ""))
        print("-" * 40)
        print(f"Номер: {index}")
        print(f"Название: {task.get('title', 'Без названия')}")
        print(f"Описание: {task.get('description', '')}")
        print(f"Срок выполнения: {task.get('deadline', '')}")
        print(f"Статус: {task.get('status', 'Не указан')}")
        print(f"Приоритет: {priority}")
    print("-" * 40)


def get_task_number(tasks):
    """Request a task number and return its index."""
    if not tasks:
        print("Список задач пуст.")
        return None

    tasks[:] = sort_tasks_by_deadline(tasks)
    show_tasks(tasks)
    while True:
        choice = input("Введите номер задачи: ").strip()
        if choice.isdigit():
            task_index = int(choice) - 1
            if 0 <= task_index < len(tasks):
                return task_index
        print("Ошибка: введите корректный номер задачи.")


def delete_task(tasks):
    """Delete a selected task."""
    task_index = get_task_number(tasks)
    if task_index is None:
        return

    deleted_task = tasks.pop(task_index)
    save_tasks(tasks)
    print(f"Задача '{deleted_task.get('title', 'Без названия')}' удалена.")


def change_status(tasks):
    """Change status of a selected task."""
    task_index = get_task_number(tasks)
    if task_index is None:
        return

    new_status = choose_status()
    tasks[task_index]["status"] = new_status
    save_tasks(tasks)
    print("Статус задачи успешно изменен.")


def print_menu():
    """Print console menu."""
    print("\nМеню планировщика задач")
    print("1. Добавить задачу")
    print("2. Просмотреть все задачи")
    print("3. Изменить статус задачи")
    print("4. Удалить задачу")
    print("5. Сортировать задачи по сроку")
    print("0. Выход")


def main():
    """Run the console task planner."""
    tasks = load_tasks()

    while True:
        print_menu()
        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            change_status(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            tasks[:] = sort_tasks_by_deadline(tasks)
            save_tasks(tasks)
            print("Задачи отсортированы по сроку выполнения.")
            show_tasks(tasks)
        elif choice == "0":
            save_tasks(tasks)
            print("До свидания!")
            break
        else:
            print("Ошибка: выберите пункт меню из списка.")


if __name__ == "__main__":
    main()
