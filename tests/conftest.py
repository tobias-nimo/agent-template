# tests/conftest.py
"""
Pytest configuration and fixtures for Agent Template tests.
"""

import sys
import pytest
from pathlib import Path

# Add src to path for imports
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))


@pytest.fixture
def project_root():
    """Return the project root directory"""
    return PROJECT_ROOT


@pytest.fixture
def prompts_dir(project_root):
    """Return the prompts directory path"""
    return project_root / "src" / "agents" / "prompts"
