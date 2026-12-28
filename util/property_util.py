import configparser
from pathlib import Path


class PropertyUtil:

    @staticmethod
    def get_property_string():
        config = configparser.ConfigParser()
        config_path = Path(__file__).resolve().parents[1] / "config.ini"

        if not config.read(config_path) or "database" not in config:
            raise FileNotFoundError("Database configuration not found")

        db = config["database"]
        driver = db.get("driver", "").strip()
        server = db.get("server", "").strip()
        port = db.get("port", "").strip()
        database = db.get("database", "").strip()

        if not driver or not server or not database:
            raise ValueError("Database configuration is incomplete")

        server_address = f"{server},{port}" if port else server

        parts = [
            f"DRIVER={{{driver}}}",
            f"SERVER={server_address}",
            f"DATABASE={database}",
        ]

        if db.getboolean("trusted_connection", fallback=True):
            parts.append("Trusted_Connection=yes")
        else:
            parts.extend([
                f"UID={db.get('username', '')}",
                f"PWD={db.get('password', '')}",
            ])

        trust_server_certificate = db.getboolean(
            "trust_server_certificate",
            fallback=True,
        )
        parts.append(
            "TrustServerCertificate="
            + ("yes" if trust_server_certificate else "no")
        )

        return ";".join(parts) + ";"
