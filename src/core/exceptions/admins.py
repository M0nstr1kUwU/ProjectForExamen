from fastapi import HTTPException, status

InactiveAdmin = HTTPException(
    status_code=status.HTTP_403_FORBIDDEN, detail="Inactive admin"
)

AdminAlreadyExists = HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail=f"Admin with that name already exists",
)
