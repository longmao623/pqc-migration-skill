import argparse
import fnmatch
import json
import os
import re
import sys
from collections import defaultdict

SKIP_DIRS = {
    ".git", "node_modules", "venv", ".venv", "env", "dist", "build", "vendor",
    "__pycache__", ".idea", ".gradle", "target", ".next", ".tox", "site-packages",
    "Pods", ".dart_tool", ".terraform", ".pytest_cache", ".mypy_cache", ".ruff_cache",
}
SKIP_FILES = {
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "Pipfile.lock",
    "go.sum", "Cargo.lock", "composer.lock", "Gemfile.lock", "uv.lock",
    "bun.lock", "Podfile.lock", "Package.resolved", "pubspec.lock", "mix.lock",
}
