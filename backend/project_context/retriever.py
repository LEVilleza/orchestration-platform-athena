
class ProjectContextRetriever:

    def retrieve(self, request: str, project_info: dict) -> dict:
        request = request.lower()

        discovered_files = project_info.get(
            "discovered_files", {}
        )

        # Identify which type of project information is relevant
        if "script" in request or "code" in request:
            categories = ["scripts"]

        elif "scene" in request:
            categories = ["scenes"]

        elif "prefab" in request:
            categories = ["prefabs"]

        else:
            categories = list(discovered_files.keys())

        # Collect requested information
        retrieved_context = {}

        for category in categories:
            retrieved_context[category] = (
                discovered_files.get(category, [])
            )

        return {
            "status": "success",
            "retrieved_context": retrieved_context,
            "context_counts": {
                category: len(files)
                for category, files in retrieved_context.items()
            }
        }
