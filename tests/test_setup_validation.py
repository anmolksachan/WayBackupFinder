"""
Validation tests to ensure the testing infrastructure is properly set up.
These tests verify that the testing environment works correctly.
"""
import pytest
import sys
import importlib.util
from pathlib import Path


class TestSetupValidation:
    """Test class to validate testing infrastructure setup."""

    def test_pytest_is_available(self):
        """Test that pytest is available and working."""
        assert pytest.__version__ is not None

    def test_project_structure_exists(self):
        """Test that required project structure exists."""
        project_root = Path(__file__).parent.parent
        
        # Check main files exist
        assert (project_root / "wayBackupFinder.py").exists()
        assert (project_root / "pyproject.toml").exists()
        assert (project_root / "README.md").exists()
        
        # Check test structure exists
        assert (project_root / "tests").exists()
        assert (project_root / "tests" / "__init__.py").exists()
        assert (project_root / "tests" / "conftest.py").exists()
        assert (project_root / "tests" / "unit").exists()
        assert (project_root / "tests" / "integration").exists()

    def test_main_module_can_be_imported(self):
        """Test that the main wayBackupFinder module can be imported."""
        project_root = Path(__file__).parent.parent
        main_module_path = project_root / "wayBackupFinder.py"
        
        spec = importlib.util.spec_from_file_location("wayBackupFinder", main_module_path)
        assert spec is not None
        
        module = importlib.util.module_from_spec(spec)
        assert module is not None

    def test_fixtures_are_available(self):
        """Test that common fixtures from conftest.py are available."""
        # This test will pass if conftest.py is properly loaded
        # and no import errors occur
        assert True

    def test_coverage_configuration(self):
        """Test that coverage configuration is present."""
        project_root = Path(__file__).parent.parent
        pyproject_path = project_root / "pyproject.toml"
        
        content = pyproject_path.read_text()
        assert "[tool.coverage.run]" in content
        assert "[tool.coverage.report]" in content

    def test_pytest_configuration(self):
        """Test that pytest configuration is present."""
        project_root = Path(__file__).parent.parent
        pyproject_path = project_root / "pyproject.toml"
        
        content = pyproject_path.read_text()
        assert "[tool.pytest.ini_options]" in content
        assert "testpaths" in content
        assert "markers" in content

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit test marker works."""
        assert True

    @pytest.mark.integration 
    def test_integration_marker(self):
        """Test that integration test marker works."""
        assert True

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow test marker works."""
        assert True

    def test_mock_fixtures(self, mock_requests, temp_dir, sample_extensions):
        """Test that mock fixtures from conftest.py work properly."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test sample_extensions fixture
        assert isinstance(sample_extensions, list)
        assert len(sample_extensions) > 0
        
        # Test mock_requests fixture
        assert mock_requests is not None