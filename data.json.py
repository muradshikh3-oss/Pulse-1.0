import os

def save_notes(notes: list[str], filename: str) -> None:
  with open(filename, "w", encoding="utf-8") as f:
    for note in notes:
      f.write(note + "\n")
def load_notes(filename: str) -> list[str]:
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
            return [line.strip() for line in lines]
    else:
        return []


# Проверка
notes = ["Купить молоко", "Учить Python", "Позвонить другу"]
save_notes(notes, "pulse_notes.txt")

loaded = load_notes("pulse_notes.txt")
for i, note in enumerate(loaded, 1):
    print(f"{i}. {note}")

print(f"\nЗагружено заметок: {len(loaded)}")