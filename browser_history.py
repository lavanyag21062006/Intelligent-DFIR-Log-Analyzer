import sqlite3
import shutil
import os

def analyze_browser_history():

    suspicious_keywords = [
        "phishing",
        "malware",
        "crack",
        "keygen",
        "hacktool",
        "darkweb"
    ]

    ioc_keywords = [
        "bit.ly",
        "tinyurl",
        "pastebin",
        "mega.nz",
        "anonfiles"
    ]

    suspicious_count = 0
    ioc_count = 0

    history_path = os.path.join(
        os.environ["LOCALAPPDATA"],
        r"Google\Chrome\User Data\Default\History"
    )

    temp_history = "temp_history.db"

    try:

        shutil.copy2(history_path, temp_history)

        conn = sqlite3.connect(temp_history)

        cursor = conn.cursor()

        cursor.execute("""
        SELECT url, title, visit_count
        FROM urls
        ORDER BY visit_count DESC
        LIMIT 10
        """)

        results = cursor.fetchall()

        print("\n===== TOP VISITED WEBSITES =====\n")

        for row in results:

            url = row[0].lower()

            for keyword in suspicious_keywords:

                if keyword in url:

                    suspicious_count += 1

                    print("\n[!] Suspicious Website Detected")
                    print("Keyword:", keyword)
                    print("URL:", row[0])

            for ioc in ioc_keywords:

                if ioc in url:

                    ioc_count += 1

                    print("\n[IOC DETECTED]")
                    print("Indicator:", ioc)
                    print("URL:", row[0])

            print("Title:", row[1])
            print("URL:", row[0])
            print("Visits:", row[2])
            print("-" * 50)

        conn.close()

        os.remove(temp_history)

        return len(results), suspicious_count, ioc_count

    except Exception as e:
        print("Error:", e)
        return 0, 0, 0