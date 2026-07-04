def maintenance_assistant(result):

    status = result["Status"]
    risk = result["Risk Level"]
    rul = result["Remaining Useful Life"]

    if risk == "High":
        return f"""
🔴 Machine condition is critical.

Reason:
The machine has a high probability of failure.

Estimated Remaining Useful Life: {rul}

Recommended Actions:
• Stop the machine if possible.
• Replace the worn tool.
• Inspect bearings and spindle.
• Check cooling system.
• Perform maintenance before next production.
"""

    elif risk == "Medium":
        return f"""
🟡 Machine needs attention.

Estimated Remaining Useful Life: {rul}

Recommended Actions:
• Inspect the machine during the next maintenance cycle.
• Monitor torque and temperature.
• Plan preventive maintenance.
"""

    else:
        return f"""
🟢 Machine is operating normally.

Estimated Remaining Useful Life: {rul}

Recommended Actions:
• Continue normal operation.
• Perform routine inspection.
• Monitor sensor values regularly.
"""