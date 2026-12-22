"""Default navigation and personal lists contributed to Dinext."""

CARDS = (
	{
		"section": "My Work",
		"element_type": "Workspace",
		"target": "Разработки",
		"label": "Development",
		"description": "GitLab-linked development operations: task and issue status, discrepancies, pipeline failures, traceability exceptions, releases, and artifacts.",
		"icon": "stock",
	},
)


def provide():
	return {
		"priority": 50,
		"sources": {"Dinext": {"items": CARDS}},
	}
