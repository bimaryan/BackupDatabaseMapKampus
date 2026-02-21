import os
from fastapi import Security, HTTPException, status
from fastapi.security.api_key import APIKeyHeader # Hapus API_KEY_HEADER

# Nama header yang akan kita cek (misal: X-API-KEY)
API_KEY_NAME = "X-API-KEY"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

def get_api_key(api_key_header: str = Security(api_key_header)):
    # Pastikan API_KEY_TOKEN sudah ada di .env bray
    if api_key_header == os.getenv("API_KEY_TOKEN"):
        return api_key_header
    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token kagak valid bray! Jangan coba-coba ya."
        )