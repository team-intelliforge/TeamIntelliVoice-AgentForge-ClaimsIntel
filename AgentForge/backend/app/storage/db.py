"""Mock 'database': plain dicts held in memory. Resets on restart."""

PROCESSES: dict[int, dict] = {}
