from pydantic import BaseModel


class FileResponse(BaseModel):
    """Модель ответа для информации о файле"""

    filename: str
    type: str
    size: int


class UploadPhotoResponse(FileResponse):
    """Модель ответа для загруженной фотографии"""

    stored_filename: str
