def count_lines(filepath: str) -> int:
    with open(filepath, "r", encoding="utf-8") as file:
        return sum(1 for _ in file)
if name == "main":
    filename = "sample.txt"
    try:
        lines_count = count_lines(filename)
        print(f"Количество строк в файле '{filename}': {lines_count}")
    except FileNotFoundError:
        print(f"Файл '{filename}' не найден.")
