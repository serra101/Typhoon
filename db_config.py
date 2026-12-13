import os


def _load_dotenv(dotenv_path):
    """Load simple KEY=VALUE pairs from a .env file into os.environ if unset."""
    if not os.path.isfile(dotenv_path):
        return
    with open(dotenv_path, "r", encoding="utf-8") as env_file:
        for raw_line in env_file:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


def get_db_config(include_database=True):
    """Return MySQL connection settings from environment variables or defaults."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    _load_dotenv(os.path.join(script_dir, ".env"))

    config = {
        "host": os.environ.get("TYPHOON_DB_HOST", "localhost"),
        "port": int(os.environ.get("TYPHOON_DB_PORT", "3306")),
        "user": os.environ.get("TYPHOON_DB_USER", "root"),
        "password": os.environ.get("TYPHOON_DB_PASSWORD", ""),
    }
    if include_database:
        config["database"] = os.environ.get("TYPHOON_DB_NAME", "typhoon")
    return config
