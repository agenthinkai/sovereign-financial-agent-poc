# Project Sovereign Alpha by AgenThink: reporting.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


# Sovereign-Financial-Agent-PoC: Bilingual Memory Summary Reporter
# This tool generates a summary of the last 24 hours of activity from ChromaDB.

import datetime
import json
from manager import MemoryManager

# Simple dictionary for English-to-Arabic translation of key terms
ARABIC_TERMS = {
    "Memory Summary Report": "تقرير ملخص الذاكرة",
    "Time Period": "الفترة الزمنية",
    "Last 24 Hours": "آخر 24 ساعة",
    "Model Activity": "نشاط النموذج",
    "Total Models Run": "إجمالي النماذج التي تم تشغيلها",
    "Compute Brokerage Activity": "نشاط وساطة الحوسبة",
    "Excess Capacity Events Logged": "أحداث السعة الفائضة المسجلة",
    "No activity recorded in the last 24 hours.": "لم يتم تسجيل أي نشاط في آخر 24 ساعة."
}

def generate_summary_report():
    """Queries ChromaDB and generates a bilingual report for the last 24 hours."""
    memory = MemoryManager()
    now = datetime.datetime.now()
    twenty_four_hours_ago = now - datetime.timedelta(hours=24)

    # --- Query Data ---
    model_events = memory.model_performance.get() # In a real high-volume scenario, you would query with a where clause
    brokerage_events = memory.brokerage_history.get()

    # --- Filter Data for the last 24 hours ---
    recent_model_runs = 0
    if model_events["metadatas"]:
        for meta in model_events["metadatas"]:
            event_time = datetime.datetime.fromisoformat(meta["timestamp"])
            if event_time > twenty_four_hours_ago:
                recent_model_runs += 1

    recent_brokerage_events = 0
    if brokerage_events["metadatas"]:
        for meta in brokerage_events["metadatas"]:
            event_time = datetime.datetime.fromisoformat(meta["timestamp"])
            if event_time > twenty_four_hours_ago:
                recent_brokerage_events += 1

    # --- Generate English Report ---
    print("--- Memory Summary Report (Last 24 Hours) ---")
    print(f"- Model Activity: {recent_model_runs} models run.")
    print(f"- Compute Brokerage: {recent_brokerage_events} excess capacity events logged.")
    print("---------------------------------------------")

    # --- Generate Arabic Report ---
    print("\n--- تقرير ملخص الذاكرة (آخر 24 ساعة) ---")
    model_activity_ar = ARABIC_TERMS["Model Activity"]
    compute_activity_ar = ARABIC_TERMS["Compute Brokerage Activity"]
    excess_events_ar = ARABIC_TERMS["Excess Capacity Events Logged"]
    print(f"- {model_activity_ar}: {recent_model_runs} نماذج تم تشغيلها.")
    print(f"- {compute_activity_ar}: {recent_brokerage_events} {excess_events_ar}.")
    print("---------------------------------------------")

if __name__ == "__main__":
    # Let's add some fresh data to make the report interesting
    print("Logging fresh events to ChromaDB for demonstration...")
    mem = MemoryManager()
    mem.log_model_run("churn_prediction", {"customer_id": "123"}, 0.75)
    mem.log_brokerage_event({"excess_capacity_gpus": [{"gpu_id": 0, "utilization_percent": 8}]})
    print("Done logging.\n")

    generate_summary_report()
