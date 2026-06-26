import time
from datetime import date, datetime

from plyer import notification

from src.api.api_client import APIClient
from src.utils.local_storage_manager import LocalStorageManager


last_api_check = 0
last_cleanup = 0


def show_notification(title, description):
    try:
        notification.notify(
            title=title,
            message=description,
            app_name="RememberBday",
            timeout=10
        )
        print("notification sent")
    except Exception as e:
        print(f"Notification Error: {e}")


def check_api():
    try:
        response = APIClient.get_birthdays()

        if response.get("success"):

            birthdays = response.get("birthdays", [])
            today = date.today()

            history = (
                LocalStorageManager()
                .load_data()
                .get("notification_history", {})
            )

            for bday_data in birthdays:

                name = bday_data.get("name", "Unknown")
                date_str = bday_data.get("date", "")

                try:
                    bday_obj = datetime.strptime(
                        date_str,
                        "%d/%m/%Y"
                    ).date()

                    bday_this_year = bday_obj.replace(
                        year=today.year
                    )

                    if bday_this_year < today:
                        bday_this_year = bday_this_year.replace(
                            year=today.year + 1
                        )

                    diff = (bday_this_year - today).days

                    if 0 <= diff <= 3 and history.get(name) is None:

                        show_notification(
                            "Upcoming birthday 🎉",
                            (
                                f"{name}'s birthday is today!"
                                if diff == 0
                                else f"{diff} days left until {name}'s birthday!"
                            )
                        )

                        LocalStorageManager().save_notification_history(name)

                except ValueError:
                    print(f"Invalid date format for {name}")

        elif response.get("status_code") == 401:

            show_notification(
                "Expired Session",
                "Please login again."
            )

    except Exception as e:
        print(f"Erro no serviço: {e}")


show_notification(
    "Service running",
    "Background service started"
)

while True:

    current_time = time.time()

    if current_time - last_api_check > 3600:
        check_api()
        last_api_check = current_time

    if current_time - last_cleanup > 86400:
        LocalStorageManager().clean_old_history()
        last_cleanup = current_time

    time.sleep(60)