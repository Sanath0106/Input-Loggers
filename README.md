# Python Input Loggers

A collection of educational tools to log keyboard and mouse input using Python.

## Tools Included

### 1. Key Logger (`key_logger/`)
Captures keystrokes and saves them to a text file.
*   **Logs to**: `key_logger/keylog.txt`
*   **Features**: Real-time terminal feedback.

### 2. Mouse Logger (`mouse_logger/`)
Captures screenshots on every mouse click.
*   **Logs to**: `mouse_logger/screenshots/`
*   **Features**: Timestamped images for visual context.

## Prerequisites
Install the required Python libraries:
```bash
pip install pynput Pillow
```

## Usage

### Running the Key Logger
1.  Navigate to the folder:
    ```bash
    cd key_logger
    ```
2.  Run the script:
    ```bash
    python keylogger.py
    ```
3.  **Stop**: Close the terminal window.

### Running the Mouse Logger
1.  Navigate to the folder:
    ```bash
    cd mouse_logger
    ```
2.  Run the script:
    ```bash
    python mouse_logger.py
    ```
3.  **Stop**: Close the terminal window.

## Disclaimer
**For educational purposes only.** Ensure you have permission before running these tools on any machine. The mouse logger can consume significant disk space.
