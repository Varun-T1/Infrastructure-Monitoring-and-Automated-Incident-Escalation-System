# ==========================================
# AUTOMATED INCIDENT ESCALATION SYSTEM
# Automatically escalates critical incidents
# every 5 seconds
# ==========================================

import pandas as pd
import time

print("===================================")
print("AUTOMATED INCIDENT ESCALATION ACTIVE")
print("===================================")

while True:

    # Load incident dataset
    df = pd.read_csv("incidents.csv")

    # Automatically assign escalation status
    df["Escalation_Status"] = df["Severity"].apply(
        lambda x: "ESCALATED" if x == "Critical" else "Normal"
    )

    # Extract escalated incidents
    escalated_df = df[df["Escalation_Status"] == "ESCALATED"]

    # Export escalated incidents
    escalated_df.to_csv("escalated_incidents.csv", index=False)

    # Escalation output
    print("\n===== ESCALATION REPORT =====")

    print(f"Escalated Incidents: {len(escalated_df)}")

    if len(escalated_df) > 0:
        print("Critical incidents escalated successfully.")
    else:
        print("No incidents require escalation.")

    print("Escalation report updated.")

    # Wait 5 seconds before next escalation cycle 
    time.sleep(5)
    