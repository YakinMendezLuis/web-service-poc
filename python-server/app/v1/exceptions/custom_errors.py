from fastapi import HTTPException, status


class JavaServerConnectionError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Error conectando al servidor Java: {detail}",
        )
