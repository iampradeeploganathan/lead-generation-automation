import schedule
import time
from main import main

def job():
    main("Non Profit Org.csv", "output/leads.xlsx", 50)

# Running daily at 10 AM
schedule.every().day.at("10:00").do(job)

print("Scheduler running...")

while True:
    schedule.run_pending()
    time.sleep(60)