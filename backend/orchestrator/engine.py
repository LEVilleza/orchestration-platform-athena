from project_context.retriever import ProjectContextRetriever

def classify_request(message: str) -> str:
    """
    Identify the type of task requested by the user.
    """

    message = message.lower()

    project_analysis_keywords = [
        "unity",
        "project",
        "script",
        "code",
        "scene",
        "prefab",
        "project structure",
        "analyse my project",
        "analyze my project",
        "inspect my project",
        "analyse my unity project",
        "analyze my unity project"
    ]

    if any(keyword in message for keyword in project_analysis_keywords):
        return "project_analysis"

    return "conversation"



def orchestrate(message: str, plugin_registry=None, project_path=None) -> dict:
    task_type = classify_request(message)

    if task_type == "project_analysis":

        if not project_path:
            return {
                "task_type": task_type,
                "status": "project_path_required",
                "response": "Please provide the path to your Unity project."
            }

        if plugin_registry is None:
            return {
                "task_type": task_type,
                "status": "plugin_unavailable",
                "response": "No plugin registry is available."
            }

        result = plugin_registry.execute(
            task_type,
            project_path
        )

        orchestration_result = {
            "task_type": task_type,
            **result
        }

        # Retrieve relevant context after successful analysis.
        if result.get("status") == "success":
            retriever = ProjectContextRetriever()

            context_result = retriever.retrieve(
                message,
                result["project_info"]
            )

            orchestration_result.update(context_result)

        return orchestration_result

    return {
        "task_type": task_type,
        "status": "ready",
        "response": "Your request has been identified as a conversational request."
    }
