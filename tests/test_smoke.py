
import sys
from pathlib import Path
from dotenv import load_dotenv
import os


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_python_version():
    assert sys.version_info[:2] == (3, 11)


def test_project_structure():
    assert (PROJECT_ROOT / "src" / "rag").is_dir()
    assert (PROJECT_ROOT / "docs").is_dir()
    assert (PROJECT_ROOT / "requirements.txt").is_file()


def test_environment_loading(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text("RAG_SMOKE_TEST=working\n")

    monkeypatch.delenv("RAG_SMOKE_TEST", raising=False)

    try:
        load_dotenv(env_file)
        assert os.getenv("RAG_SMOKE_TEST") == "working"
    finally:
        os.environ.pop("RAG_SMOKE_TEST", None)
