class AppError(Exception):
    """Application error with a stable code, mapped to a JSON body by the handler."""

    def __init__(self, code: str, message: str, status: int = 400):
        super().__init__(message)
        self.code, self.message, self.status = code, message, status
