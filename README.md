# rememberBday

**rememberBday** is a mobile app designed to ensure you never forget the birthdays of friends and family again. The app allows you to fully manage these important dates directly from your mobile phone.

> **Important:** This app is the mobile client (frontend) and relies on an external API to function correctly. Ensure the backend is configured and running. API repository: [RememberBdayAPI](https://github.com/lucca2013/RemeberBdayAPI).

---

## Features

* **Secure Authentication:** Account creation and login system to ensure your data and birthday list remain protected.
* **Birthday Management (CRUD):** Main screen where you can Create, View, Update, and Delete birthday records quickly and easily.
* **Smart Notifications:** Firebase integration to automatically send push notifications **3 days before** each birthday, ensuring enough time to plan a surprise or buy a gift.

---

## Technologies Used

The project was built using the following tools and frameworks:

* **[Python](https://www.python.org/)**: The core programming language for development.
* **[Kivy](https://kivy.org/)**: Open-source framework for cross-platform application development.
* **[KivyMD](https://kivymd.readthedocs.io/)**: A collection of Material Design-compliant components to give the Kivy interface a modern, elegant look.
* **[Firebase](https://firebase.google.com/)**: Service used for infrastructure and sending real-time push notifications.
* **[Buildozer](https://github.com/kivy/buildozer)**: Automation tool used to compile Python code directly into a native Android package (`.apk`).

---
