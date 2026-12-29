"""
Adin Lamport
wsir_scraper.py

As the PE irr reports by the Washing State Investment Board have a consistent naming pattern, I aim to find past reports that are not visible within the site, but are still intact.
"""

# ir + MMDDYY + .pdf
import requests
from datetime import date
import pandas as pd
import calendar
import time

START_YEAR = 2000
END_YEAR = 2026

OUTPUT_FILE = "wsib_historical_reports.xlsx"
HEADERS = { ""}

BASE_URL = "https://www.sib.wa.gov/docs/reports/quarterly/"

def check_pdf(url):
    response = requests.get(url, headers = {"Range": "bytes=0-4"}, stream=True, timeout=15)

    try:
        if response.status_code not in (200, 206):
            return False

        first_bytes = next(response.iter_content(5), b"")

        return first_bytes.startswith(b"%PDF-")

    finally:
        response.close()

def generate_quarter_dates(start_year, end_year):
    dates = []

    for year in range(start_year, end_year):
        for month in [3, 6, 9, 12]:
            last_day = calendar.monthrange(year, month)

            # print(last_day)
            report_date = date(year, month, last_day[1])

            dates.append(report_date)

    return dates

def date_to_filename(report_date):
    return "ir" + report_date.strftime("%m%d%y" + ".pdf")

def create_xlsx(checked_reports):
    df = pd.DataFrame(checked_reports, 
                      columns=["date", "filename", "url", "exists"])

    df.to_excel(OUTPUT_FILE, sheet_name="wsir_data", index=False)


def main():
    found_reports = []
    checked_reports = []

    dates = generate_quarter_dates(START_YEAR, END_YEAR)

    for report_date in dates:
        filename = date_to_filename(report_date)
        url = BASE_URL + filename
        
        report_exist = check_pdf(url)

        if report_exist:
            found_reports.append(filename)
            print(f"File Found! --> {filename}")

        checked_reports.append({
            "date": report_date,
            "filename": filename,
            "url": url,
            "exists": report_exist
        })

        time.sleep(0.5)

    create_xlsx(checked_reports)

    print("\n------------------------------")
    print("SCRAPING COMPLETE")
    print("------------------------------")

    print(f"Reports found: {len(found_reports)}")
    print(f"Dates checked: {len(checked_reports)}")
    print(f"Results saved to: {OUTPUT_FILE}")


main()




