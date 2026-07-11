import win32evtlog

def detect_failed_logins():

    server = 'localhost'
    log_type = 'Security'

    hand = win32evtlog.OpenEventLog(server, log_type)

    flags = (
        win32evtlog.EVENTLOG_BACKWARDS_READ |
        win32evtlog.EVENTLOG_SEQUENTIAL_READ
    )

    failed_count = 0
    return failed_count

    events = win32evtlog.ReadEventLog(hand, flags, 0)

    if events:
        for event in events:

            event_id = event.EventID & 0xFFFF

            # Windows Failed Login Event
            if event_id == 4625:

                failed_count += 1

                print("\nFailed Login Detected")
                print("Time:", event.TimeGenerated)
                print("Event ID:", event_id)
                print("-" * 40)

    print("\nTotal Failed Login Attempts:", failed_count)