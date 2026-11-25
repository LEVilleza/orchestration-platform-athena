
import unittest

from plugins.base import BasePlugin
from plugins.registry import PluginRegistry


class DummyPlugin(BasePlugin):

    def __init__(self):
        super().__init__("Dummy Plugin", "test_task")

    def execute(self, request: str) -> dict:
        return {
            "status": "success",
            "response": f"Dummy plugin received: {request}"
        }


class TestPluginRegistry(unittest.TestCase):

    def setUp(self):
        self.registry = PluginRegistry()
        self.plugin = DummyPlugin()

    def test_register_plugin(self):
        self.registry.register(self.plugin)

        self.assertIs(
            self.registry.get("test_task"),
            self.plugin
        )

    def test_execute_registered_plugin(self):
        self.registry.register(self.plugin)

        result = self.registry.execute(
            "test_task",
            "Test request"
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(
            result["response"],
            "Dummy plugin received: Test request"
        )

    def test_unregistered_plugin(self):
        result = self.registry.execute(
            "unknown_task",
            "Test request"
        )

        self.assertEqual(result["status"], "plugin_unavailable")

    def test_duplicate_registration(self):
        self.registry.register(self.plugin)

        with self.assertRaises(ValueError):
            self.registry.register(self.plugin)


if __name__ == "__main__":
    unittest.main()
