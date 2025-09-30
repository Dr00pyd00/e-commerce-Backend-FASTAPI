from fastapi import HTTPException, status



#==== Existing Email ====#

existing_email_exception =  HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail='Email already used (exixting email)'
        )


#==== Invalids Credential ====#

invalids_cred_error =  HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Invalids Credential'
        )