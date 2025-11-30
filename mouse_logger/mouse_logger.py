import os
import time
from pynput import mouse
from PIL import ImageGrab
import logging

# Create a directory for screenshots if it doesn't exist
SCREENSHOT_DIR = "screenshots"
if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

# Set up logging to console for feedback
logging.basicConfig(level=logging.INFO, format='%(asctime)s: %(message)s')

def on_click(x, y, button, pressed):
    """
    Callback function called when a mouse button is clicked.
    """
    if pressed:
        try:
            # Generate a timestamp for the filename
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            # Milliseconds for uniqueness if clicking fast
            ms = int(time.time() * 1000) % 1000
            filename = f"click_{timestamp}_{ms:03d}.png"
            filepath = os.path.join(SCREENSHOT_DIR, filename)

            # Take a screenshot of the entire screen
            # For a more advanced version, we could crop around (x, y)
            # but capturing the whole screen ensures we see the context.
            screenshot = ImageGrab.grab()
            
            # Save the screenshot
            screenshot.save(filepath)
            logging.info(f"Clicked at ({x}, {y}). Screenshot saved to {filepath}")
            
        except Exception as e:
            logging.error(f"Error taking screenshot: {e}")

# Set up the listener
print(f"Mouse logger started. Screenshots will be saved to '{os.path.abspath(SCREENSHOT_DIR)}'")
print("Close the terminal window to stop the logger.")

with mouse.Listener(on_click=on_click) as listener:
    listener.join()
