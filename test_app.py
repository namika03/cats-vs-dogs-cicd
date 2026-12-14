
from pathlib import Path

def test_application_name():
    content = Path("index.html").read_text()
    assert "Cats vs Dogs" in content

def test_application_version():
    content = Path("index.html").read_text()
    assert "Version: 2.0" in content
