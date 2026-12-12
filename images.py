from PIL import Image
from PIL.ExifTags import GPSTAGS, IFD
from PIL import UnidentifiedImageError
from enum import Enum
import re

JPEG_QUALITY = 100

class Status(Enum):
    SUCCESS = 1
    INVALID_FORMAT = 2
    DUPLICATE_FILE = 3
    ERROR_SAVING = 4
    NOT_FOUND = 5
    OTHER_ERROR = 6

def convert(source_path: str, extension: str):
    if not source_path:
        return Status.NOT_FOUND
    #TODO: check for duplicate
    # return Status.DUPLICATE_FILE

    try:
        output = Image.open(source_path)
    except FileNotFoundError:
        return Status.NOT_FOUND
    except UnidentifiedImageError:
        return Status.INVALID_FORMAT
    except Exception as e:
        return Status.OTHER_ERROR

    PATTERN = re.compile(r"[^\\/]+(?=\.[^\\/]+$)|[^\\/]+$") #catch file name from full path without extension
    match = PATTERN.search(source_path)
    output_name = match.group(0) if match else "ImageConvertOutput"

    return save_img(output, False, output_name, extension)

def save_img(img: Image, hasMetadata: bool, name: str, format: str):
    exif_bytes = img.getexif().tobytes() if hasMetadata else None

    newImg = img.copy() #faster than getdata
    if format == "JPEG" and newImg.mode in {"RGBA", "P", "LA"}:
            newImg = newImg.convert("RGB")

    save_options: dict[str, object] = {}
    if hasMetadata:
        save_options["exif"] = exif_bytes

    if format == "JPEG":
         save_options["quality"] = JPEG_QUALITY
         save_options["subsampling"] = 0
         
    try:
        newImg.save(f"{name}.{format.lower()}", format, **save_options)
    except ValueError:
        return Status.INVALID_FORMAT
    except OSError:
        return Status.DUPLICATE_FILE

    return Status.SUCCESS
