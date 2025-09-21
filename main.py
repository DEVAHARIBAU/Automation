import pyautogui
import json
import time
import logging
import os

# --- Paths ---
CONFIG_FILE = "config/menu.json"
TEMPLATE_PATH = "images/templates/"
SCREENSHOT_PATH = "screenshots/"
LOG_PATH = "logs/automation.log"

# --- Setup Folders ---
os.makedirs(SCREENSHOT_PATH, exist_ok=True)
os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

# --- Logging Setup ---
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def find_and_click(image_name):
    """Finds an image on screen and clicks"""
    img_path = os.path.join(TEMPLATE_PATH, image_name)

    logging.info(f"Searching for {image_name}...")

    location = pyautogui.locateCenterOnScreen(img_path, confidence=0.8)

    if location:
        pyautogui.click(location)
        logging.info(f"Clicked on {image_name} at {location}")
        return True
    else:
        logging.warning(f"{image_name} not found on screen.")
        return False

def take_screenshot(task_name):
    """Takes screenshot and saves"""
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f"{task_name}_{timestamp}.png"
    filepath = os.path.join(SCREENSHOT_PATH, filename)
    pyautogui.screenshot(filepath)
    logging.info(f"Screenshot saved: {filepath}")

def main():
    logging.info("🚀 Automation Started 🚀")

    # --- Initial Wait (Window Open Time) ---
    logging.info("Waiting 3 seconds for window to open...")
    time.sleep(3)

    config = load_config()
    tasks = config.get("tasks", [])
    take_ss = config.get("screenshot_after_click", True)

    for idx, task in enumerate(tasks):
        name = task["name"]
        image = task["image"]

        logging.info(f"Executing Task: {name}")
        success = find_and_click(image)

        if success and take_ss:
            take_screenshot(name)

        # --- Wait 2 seconds between tasks ---
        if idx < len(tasks) - 1:  # last task ku wait venam
            logging.info("Waiting 2 seconds before next task...")
            time.sleep(2)

    logging.info("✅ Automation Finished ✅")

if __name__ == "__main__":
    main()
