"""
Settings read from the environment, checked once at start-up.

The server refuses to start without a real JWT_SECRET and ENCRYPTION_KEY, so a
deploy can never fall back to a guessable login secret or to a throw-away key that
makes every saved broker key unreadable after a restart. Tests (and a laptop) can
set TRADEAGENT_DEV=1 to get generated values instead.
"""

import os
import secrets
from functools import lru_cache

from cryptography.fernet import Fernet
from dotenv import load_dotenv

# Settings may come from a file (NEXUS_ENV_FILE, default ./.env) when the server runs as a
# background service. Variables already set in the environment win.
load_dotenv(os.getenv("NEXUS_ENV_FILE", ".env"), override=False)

WEAK_SECRETS = {"", "changeme", "changeme-use-strong-secret-in-production", "secret"}


class ConfigError(RuntimeError):
    pass


class Settings:
    def __init__(self, env: dict | None = None):
        env = os.environ if env is None else env
        self.dev = env.get("TRADEAGENT_DEV", "") == "1"

        self.jwt_secret = env.get("JWT_SECRET", "")
        if self.jwt_secret in WEAK_SECRETS or len(self.jwt_secret) < 32:
            if not self.dev:
                raise ConfigError(
                    "JWT_SECRET must be set to a random value of at least 32 characters "
                    "(for example: python -c 'import secrets; print(secrets.token_urlsafe(48))')."
                )
            self.jwt_secret = secrets.token_urlsafe(48)
        self.jwt_hours = int(env.get("JWT_EXPIRE_HOURS", "12"))

        key = env.get("ENCRYPTION_KEY", "")
        if not key:
            if not self.dev:
                raise ConfigError(
                    "ENCRYPTION_KEY must be set (python -c 'from cryptography.fernet import Fernet; "
                    "print(Fernet.generate_key().decode())'). Keep it safe: saved keys cannot be read without it."
                )
            key = Fernet.generate_key().decode()
        try:
            self.cipher = Fernet(key.encode())
        except Exception as e:  # wrong length or not base64
            raise ConfigError(f"ENCRYPTION_KEY is not a valid Fernet key: {e}") from e

        self.database_url = env.get("DATABASE_URL", "sqlite+aiosqlite:///./tradeagent.db")
        # Single-user by design: only the first account can sign up unless this is set.
        self.allow_signup = env.get("ALLOW_SIGNUP", "") == "1"
        self.cors_origins = [o.strip() for o in env.get(
            "CORS_ORIGINS",
            "https://stockbot.madcapmedia.in,https://www.stockbot.madcapmedia.in,http://localhost:3000",
        ).split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
