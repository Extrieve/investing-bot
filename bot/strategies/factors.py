
def equal_weights(universe):
    if not universe:
        return {}
    w = 1.0/len(universe)
    return {t: w for t in universe}
