from pathlib import Path

def find_photos(folder):
    files = Path(folder)
    photos = []

    for item in files.iterdir():
        sufx = item.suffix.lower()
        if sufx == ".jpg":
            photos.append(item)
    return photos


def photo_presentation(path):
    photos = find_photos(path)
    print(f"## Found {len(photos)} photos ##")
    for photo in photos:
        print(photo.name)


if __name__ == "__main__":
    photo_presentation("photos/empty")
