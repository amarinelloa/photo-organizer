from pathlib import Path
from PIL import Image, UnidentifiedImageError

def find_photos(folder):
    files = Path(folder)
    photos = []

    for item in files.iterdir():
        sufx = item.suffix.lower()
        if sufx == ".jpg":
            photos.append(item)
    return photos


def photo_date(path):
    image = Image.open(path)
    label = image.getexif()
    drawer = label.get_ifd(34665)
    date = drawer.get(36867,"")
    return date

def photo_camera(path):
    image = Image.open(path)
    label = image.getexif()
    brand = label.get(271, "")
    model = label.get(272, "")
    return brand, model

def photo_presentation(path):
    photos = find_photos(path)
    print(f"## Found {len(photos)} photos ##")
    for photo in photos:
        print(photo.name)
        try:
            date = photo_date(photo)
            brand, model = photo_camera(photo)
            if date == "":
                date = "unknown"
            if brand == "":
                brand = "unknown"


            print(f"Date: {date}")
            print(f"Used: {brand} {model}\n")

        except UnidentifiedImageError:
            print(f"Cannot identify image file: {photo}\n")



if __name__ == "__main__":
    photo_presentation("photos")
