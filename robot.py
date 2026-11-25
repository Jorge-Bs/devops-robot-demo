def can_move(distance: float)-> bool:
    """ReturnTrueiftherobotcanmovesafely."""
    if distance<0:
        raise ValueError("Distance cannot benegative")
    return distance>0.5