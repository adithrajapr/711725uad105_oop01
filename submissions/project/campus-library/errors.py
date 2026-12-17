class LibraryError(Exception):
    """Base exception for library errors."""
    pass


class NotAvailableError(LibraryError):
    pass


class LimitReachedError(LibraryError):
    pass