"""One blueprint per file-type viewer."""
from . import code_viewer, json_viewer, markdown_viewer, mat_viewer, office_viewer, sql_viewer

BLUEPRINTS = [mat_viewer.bp, json_viewer.bp, markdown_viewer.bp, sql_viewer.bp, code_viewer.bp, office_viewer.bp]
