"""Contract and template checks for the HOPCORE custom widgets."""

import importlib.util
import sys
import types
import unittest
from pathlib import Path

from jinja2 import Environment


WIDGET_ROOT = (
    Path(__file__).resolve().parents[1]
    / "custom_widgets"
    / "HOPCORE Neon Dashboard"
)

REQUIRED_KEYS = {
    "widget_name_unique",
    "widget_name",
    "widget_library",
    "no_class",
    "widget_width",
    "widget_height",
    "custom_options",
    "widget_dashboard_head",
    "widget_dashboard_title_bar",
    "widget_dashboard_body",
    "widget_dashboard_js",
    "widget_dashboard_js_ready",
    "widget_dashboard_js_ready_end",
}

TEMPLATE_KEYS = {
    "widget_dashboard_head",
    "widget_dashboard_title_bar",
    "widget_dashboard_body",
    "widget_dashboard_js",
    "widget_dashboard_js_ready",
    "widget_dashboard_js_ready_end",
}


def install_mycodo_stubs():
    constraints = types.ModuleType("mycodo.utils.constraints_pass")
    constraints.constraints_pass_positive_value = lambda value: True
    sys.modules.setdefault("mycodo", types.ModuleType("mycodo"))
    sys.modules.setdefault("mycodo.utils", types.ModuleType("mycodo.utils"))
    sys.modules["mycodo.utils.constraints_pass"] = constraints


def load_widget(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.WIDGET_INFORMATION


class HopcoreWidgetContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        install_mycodo_stubs()
        cls.widgets = [
            (path, load_widget(path))
            for path in sorted(WIDGET_ROOT.glob("*.py"))
        ]

    def test_expected_widget_count(self):
        self.assertEqual(len(self.widgets), 4)

    def test_required_contract_keys(self):
        for path, information in self.widgets:
            with self.subTest(widget=path.name):
                self.assertFalse(REQUIRED_KEYS - information.keys())

    def test_unique_widget_and_option_names(self):
        widget_names = [info["widget_name_unique"] for _, info in self.widgets]
        self.assertEqual(len(widget_names), len(set(widget_names)))
        for path, information in self.widgets:
            option_ids = [option["id"] for option in information["custom_options"]]
            with self.subTest(widget=path.name):
                self.assertEqual(len(option_ids), len(set(option_ids)))

    def test_jinja_templates_parse(self):
        environment = Environment()
        for path, information in self.widgets:
            for key in TEMPLATE_KEYS:
                with self.subTest(widget=path.name, template=key):
                    environment.parse(information[key])


if __name__ == "__main__":
    unittest.main()
