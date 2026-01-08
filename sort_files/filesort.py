import shutil
import sys
from pathlib import Path
from typing import Optional, Union


def get_home() -> Path:
    return Path.home()


def create_folder_if_not_exists(folder_path: Path) -> Path:
    if not folder_path.exists():
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f'Создана папка {folder_path}')
    return folder_path



def organize_files(source_dir: Optional[Union[str, Path]] = '/home/err/Downloads'):
    if source_dir is None:
        source_folder = '/home/err/Downloads'
    else:
        source_folder = Path(source_dir).expanduser().resolve()

    if not source_folder.exists() or not source_folder.is_dir():
        print(f'Исходная папка {source_folder} не существует или не является директорией')
        return

    home_dir = get_home()

    file_category = {
        'Pictures': {
            'extensions': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg', '.tiff', '.heic', '.raw'],
            'target_folder': home_dir / 'Pictures'
        },
        'Documents': {
            'extensions': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx', '.csv', '.md'],
            'target_folder': home_dir / 'Documents'
        },
        'Archives': {
            'extensions': ['.zip', '.tar', '.gz', '.bz2', '.xz', '.rar', '.7z', '.deb', '.rpm', '.pkg', '.dmg'],
            'target_folder': home_dir / 'Archives'
        },
        'Music': {
            'extensions': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a', '.wma', '.opus'],
            'target_folder': home_dir / 'Music'
        },
        'Video': {
            'extensions': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v', '.mpg', '.mpeg'],
            'target_folder': home_dir / 'Videos'
        },
        'Scripts': {
            'extensions': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h', '.php', '.rb', '.go', '.rs', '.ts', '.pl'],
            'target_folder': home_dir / 'Code'
        },
        'Apps': {
            'extensions': ['.exe', '.sh', '.bin', '.app', '.bat', '.msi', '.run', '.apk'],
            'target_folder': home_dir / 'Bins'
        }
    }

    # Обратный словарь расширение -> категория
    ext_to_cat = {}
    for cat, info in file_category.items():
        for ext in info['extensions']:
            ext_to_cat[ext.lower()] = cat

    # Создать целевые папки и статистику
    statistic = {cat: 0 for cat in file_category}
    statistic['other'] = 0
    for cat, info in file_category.items():
        create_folder_if_not_exists(info['target_folder'])

    print(f'Организация файлов в {source_folder}')

    for item in source_folder.iterdir():
        if item.is_dir() or item.name.startswith('.'):
            continue

        ext = item.suffix.lower()
        cat = ext_to_cat.get(ext)

        if cat:
            target_folder = file_category[cat]['target_folder']
            target_folder = create_folder_if_not_exists(target_folder)
            try:
                target_path = target_folder / item.name
                count = 1
                while target_path.exists():
                    new_name = f"{item.stem}_{count}{item.suffix}"
                    target_path = target_folder / new_name
                    count += 1
                shutil.move(str(item), str(target_path))
                statistic[cat] += 1
                print(f"Перемещено: {item.name} -> {target_folder}/")
            except Exception as e:
                print(f"Ошибка при перемещении {item.name}: {e}")
        else:
            statistic['other'] += 1
            print(f"Пропущено (неизвестное расширение): {item.name}")

    # Вывести сводку
    print("\n=== Организация завершена ===")
    print(f"Исходная папка: {source_folder}")
    print("\nФайлы перемещены:")
    for cat, amount in statistic.items():
        if amount > 0:
            print(f"  {cat}: {amount} файлов")

    if statistic['other'] > 0:
        print(f"\nПримечание: {statistic['other']} файл(ов) не перемещены (неизвестные расширения)")


def main():
    if len(sys.argv) > 1:
        src = sys.argv[1]
    else:
        src = '/home/err/Downloads'

    print(f"Будут организованы файлы в: {src}")
    answer = input("Продолжить? (y/n): ").strip().lower()
    if answer in ('y', 'yes', 'д', 'да'):
        organize_files(src)
    else:
        print("Операция отменена.")


if __name__ == '__main__':
    main()




















    