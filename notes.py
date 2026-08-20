def add_note(notes: list[dict]) -> None:
    text = input("Напишите текст заметки: ").strip()
    tags = input("Напишите тег: ").strip()
    created = input("Напишите дату: ").strip()
    notes.append({"text": text, "tags": tags, "created": created})
    print("Заметка добавлена")
def get_notes(notes: list[dict]) -> None:
    print(f"\n--- Заметки ({len(notes)})---")
    for i, n in enumerate(notes, start=1):
        print(f"{i}. {n['text']} {n['tags']}, {n['created']}")
def delete_note(notes: list[dict]) -> None:
    number = int(input("Выберите заметку: "))
    if 0 <= number <= len(notes):
        del notes[number - 1]
        print("Заметка успешно удалена")
    else:
        print("Такой заметки нет")
    return notes
def sourch_tags(notes: list[dict]) -> None:
    keyword = input("Введите тег: ").strip().lower()
    filtered = [note for note in notes if keyword in note["tags"]]
    if filtered:
        for note in filtered:
            print(f"{note['text']} {note['tags']}")
    else:
        print("Заметки с таким тегом нет")