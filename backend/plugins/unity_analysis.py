
from pathlib import Path

from plugins.base import BasePlugin


class UnityAnalysisPlugin(BasePlugin):

    def __init__(self):
        super().__init__(
            name="Unity Project Analysis",
            task_type="project_analysis"
        )

    def execute(self, request: str) -> dict:
        project_path = Path(request).expanduser()

        if not project_path.exists():
            return {
                "status": "project_not_found",
                "response": "The specified project directory does not exist."
            }

        if not project_path.is_dir():
            return {
                "status": "invalid_path",
                "response": "The specified path is not a directory."
            }

        required_directories = ["Assets", "ProjectSettings"]
        optional_directories = ["Packages"]

        directories = {}

        for directory in required_directories + optional_directories:
            directories[directory] = (
                project_path / directory
            ).is_dir()

        is_unity_project = all(
            directories[directory]
            for directory in required_directories
        )

        if not is_unity_project:
            return {
                "status": "invalid_project",
                "response": (
                    "The selected directory does not appear to be "
                    "a valid Unity project."
                ),
                "project_info": {
                    "project_path": str(project_path.resolve()),
                    "directories": directories
                }
            }

        assets_path = project_path / "Assets"

        # Discover relevant Unity project files
        file_types = {
            "scripts": "*.cs",
            "scenes": "*.unity",
            "prefabs": "*.prefab"
        }

        discovered_files = {}

        for category, pattern in file_types.items():
            discovered_files[category] = sorted(
                str(file.relative_to(project_path))
                for file in assets_path.rglob(pattern)
                if file.is_file()
            )

        # Count immediate directory contents
        item_counts = {}

        for directory, exists in directories.items():
            if exists:
                directory_path = project_path / directory
                item_counts[directory] = sum(
                    1 for _ in directory_path.iterdir()
                )

        return {
            "status": "success",
            "response": "Unity project structure successfully analysed.",
            "project_info": {
                "project_path": str(project_path.resolve()),
                "is_unity_project": True,
                "directories": directories,
                "item_counts": item_counts,
                "discovered_files": discovered_files,
                "file_counts": {
                    category: len(files)
                    for category, files in discovered_files.items()
                }
            }
        }
