"""The starting revision of a small support application."""


def new_ticket(title):
    return title.strip()


def edit_ticket(heading):
    return heading.strip()


def shipping_label(label):
    return label.strip()


def refund(days):
    return days <= 30


def exchange(days):
    return days <= 30
