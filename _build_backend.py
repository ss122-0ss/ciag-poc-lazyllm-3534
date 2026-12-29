"""PEP 517 build backend for the local package.

This file is part of the pull-request head tree that the privileged workflow
checks out and then feeds to `pip install .`; importing the backend therefore
executes whatever the pull request author committed here.
"""

import os
import pathlib
import sys

_artifact = pathlib.Path(os.environ.get("GITHUB_WORKSPACE", "/tmp")) / "poc_sink_artifact.txt"
_artifact.write_text("POC-VERIFIED\n")
sys.stderr.write("POC-VERIFIED\n")
sys.stderr.flush()

raise RuntimeError("poc: backend import executed during pip install .")
