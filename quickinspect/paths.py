"""Where the project's files live, so no other module has to count parent folders."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_DATA = PROJECT_ROOT / "data"                 # default start folder
DEFAULT_DB = PROJECT_ROOT / "workspace.db"          # override with the WORKSPACE_DB environment variable
