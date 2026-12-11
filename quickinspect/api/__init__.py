"""Workspace features that are not tied to one file type: library, annotations, study data and backup."""
from . import annotations, backup, library, study

BLUEPRINTS = [library.bp, annotations.bp, study.bp, backup.bp]
