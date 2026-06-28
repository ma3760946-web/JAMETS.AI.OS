from app.core.banner import show_banner
from app.core.logger import Logger
from config.settings import APP_NAME, VERSION


def main():
    show_banner()

    Logger.info(f"Starting {APP_NAME}")
    Logger.info(f"Version : {VERSION}")
    Logger.info("Loading configuration...")
    Logger.info("Configuration loaded successfully.")
    Logger.info("System Ready 🚀")


if __name__ == "__main__":
    main()
