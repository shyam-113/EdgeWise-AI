def estimate_rul(tool_wear, probability):

    if probability > 0.8:
        return 3

    elif probability > 0.6:
        return 7

    elif probability > 0.4:
        return 14

    elif probability > 0.2:
        return 21

    else:

        remaining = max(1, 30 - int(tool_wear / 10))

        return remaining