from fastapi import HTTPException, status

InactiveUser = HTTPException(
    status_code=status.HTTP_403_FORBIDDEN, detail="Inactive user"
)

UserAlreadyExists = HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail=f"User with that name already exists",
)
