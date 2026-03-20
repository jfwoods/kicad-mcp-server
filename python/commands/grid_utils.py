"""
Grid utilities for KiCad schematics.

KiCad schematics use a 1.27mm (50mil) grid. Components and wires placed at
off-grid positions will look misaligned and fail to connect properly.
"""


def snap_to_grid(x: float, y: float, grid: float = 1.27) -> tuple:
    """Snap coordinates to the nearest grid point.

    Args:
        x: X coordinate in mm
        y: Y coordinate in mm
        grid: Grid spacing in mm (default 1.27mm = 50mil)

    Returns:
        (snapped_x, snapped_y) rounded to the nearest grid point
    """
    snapped_x = round(x / grid) * grid
    snapped_y = round(y / grid) * grid
    # Round to avoid floating-point artifacts (e.g. 50.799999... -> 50.8)
    snapped_x = round(snapped_x, 4)
    snapped_y = round(snapped_y, 4)
    return (snapped_x, snapped_y)
