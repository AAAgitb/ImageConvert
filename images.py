from PIL import Image
from PIL.ExifTags import GPSTAGS, IFD
from PIL import UnidentifiedImageError
from enum import Enum
from pathlib import Path

JPEG_QUALITY = 100
KEEP_METADATA = False
OUTPUT_FORMAT = ["JPG", "PNG"]

class Status(Enum):
    SUCCESS = 1
    INVALID_FORMAT = 2
    DUPLICATE_FILE = 3
    ERROR_SAVING = 4
    NOT_FOUND = 5
    OTHER_ERROR = 6

def convert(path: Path, extension: str):
    if not path.exists():
        return Status.NOT_FOUND

    if extension not in OUTPUT_FORMAT:
        return Status.INVALID_FORMAT
    
    #TODO: check for duplicate
    # return Status.DUPLICATE_FILE

    try:
        output = Image.open(path)
    except FileNotFoundError:
        return Status.NOT_FOUND
    except UnidentifiedImageError:
        return Status.INVALID_FORMAT
    except Exception as e:
        return Status.OTHER_ERROR

    output_name = path.stem

    return save_img(output, KEEP_METADATA, output_name, extension)

def save_img(img: Image, keep_metadata: bool, name: str, format: str):
    exif_bytes = img.getexif().tobytes() if keep_metadata else None

    newImg = img.copy() #faster than getdata
    if format == "JPG" and newImg.mode in {"RGBA", "P", "LA"}:
            newImg = newImg.convert("RGB")

    save_options: dict[str, object] = {}
    if keep_metadata:
        save_options["exif"] = exif_bytes

    if format == "JPG":
         save_options["quality"] = JPEG_QUALITY
         save_options["subsampling"] = 0
         
    try:
        newImg.save(f"{name}.{format.lower()}", format, **save_options)
    except ValueError:
        return Status.INVALID_FORMAT
    except OSError:
        return Status.DUPLICATE_FILE

    return Status.SUCCESS
