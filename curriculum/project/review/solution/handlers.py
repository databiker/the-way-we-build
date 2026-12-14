"""The starting revision of a small support application."""


def _normalize_ticket_title(title):
    return " ".join(title.split())


def new_ticket(title):
    return _normalize_ticket_title(title)


def edit_ticket(heading):
    return _normalize_ticket_title(heading)


def shipping_label(label):
    return label.strip()


def refund(days):
    return days <= 30


def exchange(days):
    return days <= 30
