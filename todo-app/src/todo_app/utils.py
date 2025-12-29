import datetime

def format_date(dt: datetime.datetime) -> str:
    """Formats a datetime object into a user-friendly string."""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def truncate_string(text: str, max_length: int) -> str:
    """Truncates a string if it exceeds the maximum length."""
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text

def get_status_indicator(is_complete: bool) -> str:
    """Returns a visual indicator for the task status."""
    return "✓" if is_complete else "✗"
