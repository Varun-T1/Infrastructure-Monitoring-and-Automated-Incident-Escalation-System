# ==========================================
# TASK 12: AUTOMATED INFRASTRUCTURE MONITORING LOOP
# Runs every 10 minutes automatically
# ==========================================

import pandas as pd
import time
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

while True:

    # Load incident dataset
    df = pd.read_csv(os.path.join(script_dir, "incidents.csv"))

    # Identify critical incidents
    critical_df = df[df["Severity"] == "Critical"]

    # Export escalated incidents
    critical_df.to_csv(os.path.join(script_dir, "escalated_incidents.csv"), index=False)

    # Generate monitoring status
    print("===================================")
    print("INFRASTRUCTURE MONITORING ACTIVE")
    print("===================================")

    print(f"Total Incidents: {len(df)}")

    print(f"Critical Incidents: {len(critical_df)}")

    if len(critical_df) > 1000:
        print("ALERT: Critical infrastructure incidents detected!")
    else:
        print("Infrastructure environment stable.")

    print("\nNext monitoring cycle in 10 minutes...")
    
    # Wait for 10 minutes
    time.sleep(10)