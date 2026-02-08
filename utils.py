def format_number(value):
    text = str(abs(value)).replace(".", "").replace("-", "")
    if len(text) > 15:
        return f"{value:.6e}"
    return str(value)
