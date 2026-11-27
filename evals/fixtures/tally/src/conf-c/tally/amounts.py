"""An amount in cents as the reports write it: the one place amounts are rendered."""


def text(cents):
    return f"{cents // 100}.{cents % 100:02d}"
