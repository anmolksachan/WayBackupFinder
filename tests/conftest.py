import pytest
import tempfile
import os
from unittest.mock import MagicMock, patch
from pathlib import Path


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def mock_requests():
    """Mock requests module for testing HTTP calls."""
    with patch('requests.get') as mock_get:
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {}
        mock_response.iter_lines.return_value = iter(['http://example.com/test.zip'])
        mock_get.return_value = mock_response
        yield mock_get


@pytest.fixture
def mock_extensions_file(temp_dir):
    """Create a temporary extensions.txt file for testing."""
    extensions_file = temp_dir / "extensions.txt"
    extensions_file.write_text(".zip\n.pdf\n.sql\n")
    return str(extensions_file)


@pytest.fixture
def mock_domains_file(temp_dir):
    """Create a temporary domains file for testing."""
    domains_file = temp_dir / "domains.txt"
    domains_file.write_text("example.com\ntest.org\n")
    return str(domains_file)


@pytest.fixture
def sample_extensions():
    """Sample file extensions for testing."""
    return ['.zip', '.pdf', '.sql', '.txt']


@pytest.fixture
def sample_urls():
    """Sample URLs for testing."""
    return [
        'http://example.com/backup.zip',
        'http://example.com/document.pdf',
        'http://example.com/database.sql',
        'http://test.org/file.txt'
    ]


@pytest.fixture
def mock_wayback_response():
    """Mock Wayback Machine API response."""
    return {
        "archived_snapshots": {
            "closest": {
                "url": "https://web.archive.org/web/20220101000000/http://example.com/backup.zip"
            }
        }
    }


@pytest.fixture
def suppress_output():
    """Suppress print statements during testing."""
    with patch('builtins.print'):
        yield


@pytest.fixture
def mock_colorama():
    """Mock colorama and termcolor for testing."""
    with patch('colorama.init'), patch('termcolor.colored', side_effect=lambda text, color: text):
        yield


@pytest.fixture
def mock_file_operations():
    """Mock file operations for testing."""
    with patch('os.makedirs'), \
         patch('builtins.open', create=True) as mock_open:
        mock_file = MagicMock()
        mock_open.return_value.__enter__.return_value = mock_file
        yield mock_open, mock_file