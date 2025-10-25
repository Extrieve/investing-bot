
def ladder_weights(universe):
    if not universe:
        return {}
    # crude ladder: heavier to short duration if risk-off
    # here we just equal-weight; plug a rates model later
    w = 1.0/len(universe)
    return {t: w for t in universe}
