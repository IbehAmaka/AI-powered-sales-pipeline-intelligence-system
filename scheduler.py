import schedule
import time
from extract_kpis import extract_kpis
from generate_narrative import generate_narrative
from send_email import send_email

def weekly_report():
    print("Running weekly pipeline report...")
    try:
        kpis = extract_kpis()
        narrative = generate_narrative(kpis)
        
        with open("ai_narrative.txt", "w", 
                  encoding="utf-8") as f:
            f.write(narrative)
        
        send_email(narrative, kpis)
        print("✅ Weekly report complete!")
    except Exception as e:
        print(f"❌ Error: {e}")

# Run every Monday at 8:00 AM
schedule.every().monday.at("08:00").do(weekly_report)

print("✅ Scheduler running...")
print("Next run: Monday 8:00 AM")

# Run once immediately for testing
weekly_report()

while True:
    schedule.run_pending()
    time.sleep(60)