import threading
import time
from datetime import datetime

alarms = []


def check_alarms():
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")

        for alarm in alarms[:]:
            if current_time == alarm:
                print("\n" + "=" * 40)
                print(f"⏰ ALARM! It's {alarm}")
                print("=" * 40)
                alarms.remove(alarm)

        time.sleep(1)


def set_alarm():
    alarm_time = input("Enter alarm time (HH:MM:SS): ")

    try:
        datetime.strptime(alarm_time, "%H:%M:%S")
        alarms.append(alarm_time)
        print(f"✅ Alarm set for {alarm_time}")
    except ValueError:
        print("❌ Invalid format. Use HH:MM:SS")


def view_alarms():
    if not alarms:
        print("No active alarms.")
        return

    print("\nActive Alarms:")
    for i, alarm in enumerate(alarms, start=1):
        print(f"{i}. {alarm}")


def main():
    monitor_thread = threading.Thread(
        target=check_alarms,
        daemon=True
    )
    monitor_thread.start()

    while True:
        print("\n=== Alarm Clock CLI ===")
        print("1. Set Alarm")
        print("2. View Alarms")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            set_alarm()

        elif choice == "2":
            view_alarms()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()