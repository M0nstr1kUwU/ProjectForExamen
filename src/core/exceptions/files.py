from fastapi import HTTPException, status

IncorrectFileType = HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail="Incorrect file type",
)
