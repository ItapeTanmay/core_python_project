"""
Utility module for consistent and professional output formatting
"""

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*70)
    print(f"  {title.upper()}")
    print("="*70)


def print_table(headers, rows, max_widths=None):
    """
    Print a formatted table with headers and rows
    
    Args:
        headers: List of column headers
        rows: List of tuples/lists representing rows
        max_widths: Optional list of max widths for each column
    """
    if not headers or not rows:
        print("No data to display.")
        return
    
    # Calculate column widths
    num_cols = len(headers)
    if max_widths is None:
        widths = [len(str(h)) for h in headers]
        for row in rows:
            for i, cell in enumerate(row):
                widths[i] = max(widths[i], len(str(cell)))
    else:
        widths = max_widths
    
    # Ensure minimum width
    widths = [max(w, 10) for w in widths]
    
    # Print header
    header_row = " | ".join(str(h).ljust(widths[i]) for i, h in enumerate(headers))
    print("┌" + "┬".join("─" * (w + 2) for w in widths) + "┐")
    print("│ " + " │ ".join(str(h).ljust(widths[i]) for i, h in enumerate(headers)) + " │")
    print("├" + "┼".join("─" * (w + 2) for w in widths) + "┤")
    
    # Print rows
    for row in rows:
        print("│ " + " │ ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(row)) + " │")
    
    print("└" + "┴".join("─" * (w + 2) for w in widths) + "┘")


def print_simple_table(headers, rows):
    """
    Print a simple formatted table without box drawing
    
    Args:
        headers: List of column headers
        rows: List of tuples/lists representing rows
    """
    if not headers or not rows:
        print("No data to display.")
        return
    
    # Calculate column widths
    widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))
    
    # Print header with separators
    separator = "─" * sum(widths) + ("─" * 3 * len(headers))
    print(separator)
    print(" | ".join(str(h).ljust(widths[i]) for i, h in enumerate(headers)))
    print(separator)
    
    # Print rows
    for row in rows:
        print(" | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(row)))
    
    print(separator)


def print_key_value_pair(key, value):
    """Print a key-value pair nicely formatted"""
    print(f"  {key:.<40} {value}")


def print_success(message):
    """Print a success message"""
    print(f"\n✓ {message}")


def print_error(message):
    """Print an error message"""
    print(f"\n✗ {message}")


def print_info(message):
    """Print an info message"""
    print(f"\n➤ {message}")


def print_divider():
    """Print a divider line"""
    print("─" * 70)


def format_currency(amount):
    """Format amount as currency"""
    return f"₹ {amount:,.2f}"


def format_date(date_str):
    """Format date string"""
    return str(date_str)


def print_attendance_summary(batch_name, present, absent, total):
    """Print attendance summary for a batch"""
    percentage = (present / total * 100) if total > 0 else 0
    print(f"  {batch_name:.<40} Present: {present} | Absent: {absent} | Total: {total} ({percentage:.1f}%)")
