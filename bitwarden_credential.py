"""Bitwarden credential management for retrieving secrets.

Supports both local and Robocorp environments.
"""

import json
import logging
import os
import subprocess
from typing import Dict, List, Optional


class BitwardenCredentialManagement:
    """Manage credentials from Bitwarden."""

    def __init__(self):
        """Initialize Bitwarden credential management."""
        self.is_robocorp = self._detect_robocorp_environment()
        self.bw_session = None
        if not self.is_robocorp:
            self._unlock_bitwarden()

    def _detect_robocorp_environment(self) -> bool:
        """Detect if running in Robocorp environment.

        Returns:
            bool: True if in Robocorp, False otherwise.
        """
        return (
            os.getenv("RPA_SECRET_MANAGER") == "Robocorp.Vault.FileSecrets"
            or os.getenv("RC_ENVIRONMENT") is not None
            or os.path.exists("/tmp/robocorp-temp")
        )

    def _unlock_bitwarden(self) -> bool:
        """Unlock Bitwarden vault (local only).

        Returns:
            bool: True if unlocked successfully, False otherwise.
        """
        try:
            result = subprocess.run(["bw", "status"], capture_output=True, text=True, check=False)
            status = json.loads(result.stdout)
            if status.get("status") == "unlocked":
                self.bw_session = status.get("session")
                logging.info("Bitwarden already unlocked")
                return True

            bw_password = os.getenv("BITWARDEN_PASSWORD")
            if not bw_password:
                logging.warning("BITWARDEN_PASSWORD not set, trying to unlock interactively")
                return False

            result = subprocess.run(
                ["bw", "unlock", "--passwordenv", "BITWARDEN_PASSWORD", "--raw"],
                capture_output=True,
                text=True,
                check=True,
            )
            self.bw_session = result.stdout.strip()
            logging.info("Bitwarden unlocked successfully")
            return True
        except subprocess.CalledProcessError as e:
            logging.error(f"Failed to unlock Bitwarden: {e.stderr}")
            return False
        except FileNotFoundError:
            logging.warning("Bitwarden CLI not found. Using Robocorp Vault or environment variables.")
            return False

    def _get_from_robocorp_vault(self, item_name: str) -> Optional[Dict]:
        """Get credential from Robocorp Vault.

        Args:
            item_name (str): Name of the credential item.

        Returns:
            Optional[Dict]: Credential dictionary or None.
        """
        try:
            from RPA.Robocorp.Vault import Vault

            vault = Vault()
            secret = vault.get_secret(item_name)
            logging.info(f"Retrieved {item_name} from Robocorp Vault")
            return secret
        except ImportError:
            logging.warning("RPA.Robocorp.Vault not available")
            return None
        except Exception as e:
            logging.error(f"Error retrieving from Robocorp Vault: {str(e)}")
            return None

    def _get_from_bitwarden(self, item_name: str) -> Optional[Dict]:
        """Get credential from Bitwarden (local).

        Args:
            item_name (str): Name of the credential item.

        Returns:
            Optional[Dict]: Credential dictionary or None.
        """
        if not self.bw_session:
            logging.error("Bitwarden not unlocked")
            return None

        try:
            result = subprocess.run(
                ["bw", "list", "items", "--search", item_name, "--session", self.bw_session],
                capture_output=True,
                text=True,
                check=True,
            )
            items = json.loads(result.stdout)
            if not items:
                logging.warning(f"Item '{item_name}' not found in Bitwarden")
                return None

            item = items[0]
            credential = {}

            if "login" in item:
                login = item["login"]
                credential["username"] = login.get("username", "")
                credential["password"] = login.get("password", "")

            if "fields" in item:
                for field in item["fields"]:
                    credential[field.get("name", "")] = field.get("value", "")

            logging.info(f"Retrieved {item_name} from Bitwarden")
            return credential
        except subprocess.CalledProcessError as e:
            logging.error(f"Error retrieving from Bitwarden: {e.stderr}")
            return None
        except json.JSONDecodeError as e:
            logging.error(f"Error parsing Bitwarden response: {str(e)}")
            return None

    def _get_from_environment(self, item_name: str) -> Optional[Dict]:
        """Get credential from environment variables (fallback).

        Args:
            item_name (str): Name of the credential item.

        Returns:
            Optional[Dict]: Credential dictionary or None.
        """
        username = os.getenv(f"{item_name.upper()}_USERNAME") or os.getenv(f"{item_name.upper()}_USER")
        password = os.getenv(f"{item_name.upper()}_PASSWORD") or os.getenv(f"{item_name.upper()}_PASS")

        if username and password:
            logging.info(f"Retrieved {item_name} from environment variables")
            return {"username": username, "password": password}

        return None

    def get_credential(self, item_name: str) -> Optional[Dict]:
        """Get a single credential by name.

        Args:
            item_name (str): Name of the credential item.

        Returns:
            Optional[Dict]: Credential dictionary or None.
        """
        if self.is_robocorp:
            credential = self._get_from_robocorp_vault(item_name)
            if credential:
                return credential

        credential = self._get_from_bitwarden(item_name)
        if credential:
            return credential

        credential = self._get_from_environment(item_name)
        if credential:
            return credential

        logging.error(f"Could not retrieve credential: {item_name}")
        return None

    def get_bitwarden_credentials(self, items_list: List[str]) -> Dict[str, Dict]:
        """Get multiple credentials from Bitwarden/Robocorp Vault.

        Args:
            items_list (List[str]): List of credential item names.

        Returns:
            Dict[str, Dict]: Dictionary of credentials keyed by item name.
        """
        credentials = {}
        for item_name in items_list:
            credential = self.get_credential(item_name)
            if credential:
                credentials[item_name] = credential
            else:
                logging.warning(f"Failed to retrieve credential: {item_name}")
        return credentials
