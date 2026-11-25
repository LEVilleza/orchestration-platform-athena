from plugins.base import BasePlugin


class PluginRegistry:

    def __init__(self):
        self.plugins = {}

    def register(self, plugin: BasePlugin):
        if plugin.task_type in self.plugins:
            raise ValueError(
                f"A plugin for '{plugin.task_type}' is already registered."
            )

        self.plugins[plugin.task_type] = plugin

    def get(self, task_type: str):
        return self.plugins.get(task_type)

    def execute(self, task_type: str, request: str) -> dict:
        plugin = self.get(task_type)

        if plugin is None:
            return {
                "status": "plugin_unavailable",
                "response": f"No plugin is registered for '{task_type}'."
            }

        return plugin.execute(request)
