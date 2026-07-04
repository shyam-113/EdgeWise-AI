def explain_prediction(machine_data):

    reasons = []

    if machine_data[5] > 200:
        reasons.append("High tool wear detected.")

    if machine_data[4] > 60:
        reasons.append("Torque is above the safe operating limit.")

    if machine_data[1] > 303:
        reasons.append("Air temperature is higher than normal.")

    if machine_data[2] > 313:
        reasons.append("Process temperature is higher than normal.")

    if machine_data[3] > 2500:
        reasons.append("Rotational speed is unusually high.")

    if len(reasons) == 0:
        reasons.append("Machine parameters are within the normal operating range.")

    return reasons