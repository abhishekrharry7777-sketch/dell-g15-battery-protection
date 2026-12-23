# Dell G15 Smart Battery Protection

A lightweight Windows desktop utility that monitors battery percentage and AC power connection, then displays reminders at configured thresholds.

## Features

- Low-battery reminder at **40% or below while unplugged**.
- Charge reminder at **75% or above while plugged in**.
- Reminders clear when the charger state changes as expected.
- Dashboard with battery percentage, AC status, and threshold settings.
- Battery status checked every five seconds.
- Optional automatic launch after Windows sign-in.
- Emergency exit using `Ctrl + Alt + Q` or `Esc`.

## Requirements

- Windows 10 or Windows 11
- Python 3.10 or newer
- `psutil`

## Installation

1. Download or clone this repository.
2. Open Command Prompt in the project directory.
3. Install the dependency:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Start the application:

   ```powershell
   py battery_guard.py
   ```

## Automatic startup

Double-click `enable_startup.bat` once to start the app automatically after you sign in to Windows.

To remove automatic startup, double-click `disable_startup.bat`.

Keep the project directory in the same location after enabling startup. The app starts after user sign-in, not before the Windows login screen.

## Configuration

Edit these values near the top of `battery_guard.py`:

```python
LOW_THRESHOLD = 40
HIGH_THRESHOLD = 75
POLL_SECONDS = 5
```

## Important limitations

This application provides a **visual reminder only**. It is not a secure Windows lock and cannot prevent every application or user action. It does not electrically stop charging at 75%.

For a hardware charging limit, check Dell BIOS or a Dell battery-management utility supported by your exact laptop model.

## Emergency exit

Press `Ctrl + Alt + Q` or `Esc`, then confirm. You can also use the Emergency exit button.

## Project structure

```text
dell-g15-battery-protection/
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── bug_report.md
├── .gitignore
├── LICENSE
├── README.md
├── battery_guard.py
├── disable_startup.bat
├── enable_startup.bat
└── requirements.txt
```

## Contributing

Bug reports and improvements are welcome. Include your Windows version, Python version, and reproduction steps. Remove personal information from screenshots and logs before sharing.
