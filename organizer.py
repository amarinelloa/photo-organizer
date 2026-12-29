from pathlib import Path
from PIL import Image, UnidentifiedImageError

def find_photos(folder):
    files = Path(folder)
    photos = []
    if not files.exists():
        raise FileNotFoundError(f"No such file or directory: {folder}")

    for item in files.iterdir():
        sufx = item.suffix.lower()
        if sufx == ".jpg":
            photos.append(item)
    return photos

class Photo:
    def __init__(self, path):
        self.path = path
        self.exif = Image.open(self.path).getexif()

    
    def date(self):
        drawer = self.exif.get_ifd(34665)
        date = drawer.get(36867,"")
        return date


    def camera(self):
        brand = self.exif.get(271, "")
        model = self.exif.get(272, "")
        return brand, model

    def folder_name(self):
        try:
            day, _ = self.date().split(" ")
            return day.replace(":", "-")

        except ValueError:
            return "unknown"

def photo_presentation(path):
    photos = find_photos(path)
    print(f"## Found {len(photos)} photos ##")
    for photo_path in photos:
        print(photo_path.name)
        try:
            photo = Photo(photo_path)
            date = photo.date()
            brand, model = photo.camera()
            if date == "":
                date = "unknown"
            if brand == "":
                brand = "unknown"


            print(f"Date: {date}")
            print(f"Used: {brand} {model}")

        except UnidentifiedImageError:
            print(f"Cannot identify image file: {photo_path}\n")

def organize_photos(path):
    photos = find_photos(path)
    for photo_path in photos:
        try:
            photo = Photo(photo_path)
            sorted_path = Path("sorted_photos") / photo.folder_name() /photo.path.name
            print(f"Would copy: {photo_path} -> {sorted_path}")
        except UnidentifiedImageError:
            sorted_path = Path("sorted_photos") / "unknown" /photo_path.name
            print(f"Would copy: {photo_path} -> {sorted_path}")


if __name__ == "__main__":
    try:
        photo_presentation("photos")
        organize_photos("photos")
    except FileNotFoundError as error:
        print(f"Problem: {error}")

