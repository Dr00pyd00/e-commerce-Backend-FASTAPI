from fastapi import HTTPException, status


invalid_cred_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail='Invalids Credential',
    headers={"WWW-Authenticate": "Bearer"}
)