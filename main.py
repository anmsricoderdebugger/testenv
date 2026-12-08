import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()


def main() -> None:
    app_name = os.getenv("APP_NAME", "MyPythonApp")
    environment = os.getenv("APP_ENV", "development")
    debug = os.getenv("DEBUG", "False").lower() in ("true", "1", "yes")
    api_key = os.getenv("API_KEY")

    print(f"Starting {app_name} in [{environment}] mode (debug={debug})")

    if not api_key or api_key == "your_api_key_here":
        print("Warning: API_KEY is not configured. Update your .env file.")
    else:
        masked_key = f"{api_key[:4]}...{api_key[-4:]}" if len(api_key) > 8 else "****"
        print(f"Loaded API_KEY: {masked_key}")


if __name__ == "__main__":
    main()
