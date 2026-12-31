"""Safety-level re-export of shared workspace path validation."""

from nlce.workspace_paths import UnsafePathError, validate_workspace_path

__all__ = ["UnsafePathError", "validate_workspace_path"]
