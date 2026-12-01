"""Exception hierarchy. The CLI prints any `AocError` as a one-line message."""


class AocError(Exception):
    """Base class for all expected (user-facing) errors."""


class DateError(AocError):
    """Requested year/day is invalid or not unlocked yet."""


class ConfigError(AocError):
    """Missing or malformed configuration (.env / environment)."""


class AuthError(AocError):
    """The session cookie is missing, invalid or expired."""


class NetworkError(AocError):
    """adventofcode.com could not be reached."""


class HttpError(AocError):
    """The server answered with an unexpected HTTP status."""
