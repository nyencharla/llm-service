import os
import sys
from pathlib import Path

# Ensure project root is importable when running `python llm_app/run.py` and for uvicorn reload workers.
_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
_pypath = os.environ.get("PYTHONPATH", "")
os.environ["PYTHONPATH"] = str(_ROOT) if not _pypath else f"{_ROOT}{os.pathsep}{_pypath}"

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "llm_app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )