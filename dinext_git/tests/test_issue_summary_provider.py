"""Keep legacy summary writes unless the installed Helpdesk handles a moved Issue."""

import json
from unittest import TestCase
from unittest.mock import Mock, patch

from dinext_git.services.gitlab import projector


class TestIssueSummaryProvider(TestCase):
    def test_routes_only_active_helpdesk_issues(self):
        summary = {
            "development_status": "In Progress",
            "artifact_count": 2,
            "artifact_types": ["branch"],
            "last_pipeline_status": "success",
            "last_deployment_status": None,
            "discrepancy_flags": [],
            "last_merge_request": None,
        }
        frappe = Mock(as_json=json.dumps)
        with patch.object(projector, "frappe", frappe), patch.object(
            projector, "collect_work_item_summary", return_value=summary
        ):
            frappe.get_installed_apps.return_value = []
            self.assertEqual(projector.update_work_item_summary("Issue", "TEST"), summary)
            frappe.get_hooks.assert_not_called()
            frappe.db.set_value.assert_called_once()

            frappe.db.reset_mock()
            frappe.get_installed_apps.return_value = ["helpdesk"]
            frappe.get_hooks.return_value = ["fixture"]
            provider = frappe.get_attr.return_value
            provider.return_value = True
            self.assertEqual(projector.update_work_item_summary("Issue", "TEST"), summary)
            provider.assert_called_once_with("Issue", "TEST", summary)
            frappe.db.set_value.assert_not_called()

            provider.return_value = False
            projector.update_work_item_summary("Issue", "TEST")
            frappe.db.set_value.assert_called_once()

            frappe.reset_mock()
            projector.update_work_item_summary("Task", "TEST")
            frappe.get_hooks.assert_not_called()
            frappe.db.set_value.assert_called_once()
