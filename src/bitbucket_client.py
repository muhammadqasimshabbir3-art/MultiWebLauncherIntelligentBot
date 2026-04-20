"""Bitbucket API client for repository operations."""

import os
from typing import Optional

import requests

from src.config import CONFIG


class BitbucketClient:
    """Client for Bitbucket API operations."""

    def __init__(self, username: Optional[str] = None, password: Optional[str] = None) -> None:
        """Initialize Bitbucket client.

        Args:
            username: Bitbucket username (from environment if not provided)
            password: Bitbucket password (from environment if not provided)
        """
        self.username = username or CONFIG.BITBUCKET.BITBUCKET_USERNAME or os.getenv("BITBUCKET_USERNAME", "")
        self.password = password or CONFIG.BITBUCKET.BITBUCKET_PASSWORD or os.getenv("BITBUCKET_PASSWORD", "")

        if not self.username or not self.password:
            raise ValueError("Bitbucket username and password are required")

        self.base_url = "https://api.bitbucket.org/2.0"
        self.auth = (self.username, self.password)

    def get_repository_info(self, workspace: str, repo_slug: str) -> dict:
        """Get repository information.

        Args:
            workspace: Bitbucket workspace
            repo_slug: Repository slug

        Returns:
            Repository information dictionary
        """
        url = f"{self.base_url}/repositories/{workspace}/{repo_slug}"
        response = requests.get(url, auth=self.auth)
        response.raise_for_status()
        return response.json()

    def get_pipelines(self, workspace: str, repo_slug: str) -> list:
        """Get pipeline runs for a repository.

        Args:
            workspace: Bitbucket workspace
            repo_slug: Repository slug

        Returns:
            List of pipeline runs
        """
        url = f"{self.base_url}/repositories/{workspace}/{repo_slug}/pipelines"
        response = requests.get(url, auth=self.auth)
        response.raise_for_status()
        return response.json().get("values", [])

    def trigger_pipeline(self, workspace: str, repo_slug: str, branch: str = "master") -> dict:
        """Trigger a pipeline for a repository.

        Args:
            workspace: Bitbucket workspace
            repo_slug: Repository slug
            branch: Branch name to trigger pipeline for

        Returns:
            Pipeline trigger response
        """
        url = f"{self.base_url}/repositories/{workspace}/{repo_slug}/pipelines"
        data = {"target": {"ref_type": "branch", "type": "pipeline_ref_target", "ref_name": branch}}
        response = requests.post(url, json=data, auth=self.auth)
        response.raise_for_status()
        return response.json()
