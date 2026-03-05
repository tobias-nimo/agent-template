# tests/test_config.py
"""
Tests for configuration module.
"""

import os
import pytest
from pathlib import Path


class TestProjectStructure:
    """Tests for expected project directory structure"""

    def test_project_root_exists(self, project_root):
        assert project_root.exists(), f"Project root not found: {project_root}"

    def test_src_directory_exists(self, project_root):
        assert (project_root / "src").exists()

    def test_agents_directory_exists(self, project_root):
        assert (project_root / "src" / "agents").exists()

    def test_tools_directory_exists(self, project_root):
        assert (project_root / "src" / "tools").exists()

    def test_prompts_directory_exists(self, project_root):
        assert (project_root / "src" / "prompts").exists()


class TestConfigImport:
    """Tests for config module import"""

    def test_settings_imports(self):
        try:
            from config import settings
        except ImportError as e:
            pytest.fail(f"Failed to import settings: {e}")

    def test_settings_has_expected_fields(self):
        from config import settings
        assert hasattr(settings, "groq_api_key")
        assert hasattr(settings, "tavily_api_key")
        assert hasattr(settings, "debug")


class TestEnvironmentVariables:
    """Tests for environment variable handling"""

    def test_env_file_exists(self, project_root):
        env_file = project_root / ".env"
        if not env_file.exists():
            pytest.skip(".env file not found - this is optional for testing")

    def test_llm_provider_configured(self):
        openai_configured = bool(os.environ.get("OPENAI_API_KEY"))
        groq_configured = bool(os.environ.get("GROQ_API_KEY"))

        if not (openai_configured or groq_configured):
            pytest.skip("No LLM provider configured - skipping LLM tests")
