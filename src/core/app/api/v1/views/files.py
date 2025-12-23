from os.path import splitext
from uuid import uuid4
from aiofiles import open as aio_open
from fastapi import APIRouter, UploadFile, HTTPException
from fastapi.responses import FileResponse
from config import settings
from core.exceptions import IncorrectFileType
from core.schemas import UploadPhotoResponse
import os

router = APIRouter(tags=["files"])


@router.get("/{filename}")
async def get_file(filename: str):
    """
    Получить файл по имени.
    """
    file_path = settings.photos_path / filename
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path)


@router.post("/upload-photo", response_model=UploadPhotoResponse)
async def upload_file(photo: UploadFile):
    """
    Загрузить фотографию на сервер.

    Args:
        photo (UploadFile): Загружаемый файл изображения (JPEG или PNG).

    Returns:
        UploadPhotoResponse: Информация о загруженном файле, включая:
            - filename: исходное имя файла.
            - type: MIME‑тип файла.
            - size: размер файла в байтах.
            - stored_filename: уникальное имя файла, сохранённое на сервере.

    Raises:
        IncorrectFileType: Если загружаемый файл не является изображением
        формата JPEG или PNG.
    """
    if photo.content_type not in {"image/jpeg", "image/png"}:
        raise IncorrectFileType

    ext = splitext(photo.filename)[1].lower()
    filename = f"{uuid4()}{ext}"

    async with aio_open(settings.photos_path / filename, "wb") as f:
        await f.write(await photo.read())
    return UploadPhotoResponse(
        filename=photo.filename,
        type=photo.content_type,
        size=photo.size,
        stored_filename=filename,
    )
