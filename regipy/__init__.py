"""OS-independent Python library for parsing offline Windows registry hives.

regipy is a forensic-focused library for parsing Windows registry hive files
(files with REGF header). It provides both a Python API and CLI tools for
forensic analysis and incident response (DFIR) workflows, including:

- Parsing offline registry hives without Windows dependencies
- Recursive traversal of keys and values from any path
- Transaction log recovery (dirty hive reconstruction)
- Hive comparison/diffing (like RegShot)
- Extensible plugin system for artifact extraction
- Timeline generation for forensic analysis
"""

from .registry import *  # noqa: F401, F403

__title__ = "regipy"
__version__ = "6.2.1"
