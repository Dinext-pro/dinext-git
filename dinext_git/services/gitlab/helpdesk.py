"""Resolve native Helpdesk work items through the optional app's provider."""

import re

import frappe


TICKET = "HD Ticket"
TICKET_KEY = re.compile(r"\bHD-TICKET-(?P<name>[0-9]+)\b", re.IGNORECASE)


def ticket_key(name: str) -> str:
	return f"HD-TICKET-{name}"


def ticket_context(name: str, *, permission: str | None = None) -> dict | None:
	if "helpdesk" not in frappe.get_installed_apps():
		return None
	for provider in frappe.get_hooks("dinext_git_ticket_context"):
		if context := frappe.get_attr(provider)(name, permission=permission):
			return {"doctype": TICKET, "name": name, "key": ticket_key(name), **context}
	return None
