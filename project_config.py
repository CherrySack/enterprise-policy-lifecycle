"""Workspace fields and calculation selection."""
def field(key, label, kind="text", choices=(), default=""):
    return dict(key=key, label=label, kind=kind, choices=choices, default=default)


OWNER = field("owner", "Responsible owner")
NAME = field("name", "Record name")
DATE = field("due", "Next review / due date", "date")
STATUS = field("status", "Status", "select", ("Planned", "In progress", "Complete"))
NOTES = field("notes", "Notes", "long")
LIKELIHOOD = field("likelihood", "Likelihood (1–5)", "scale", default=3)
IMPACT = field("impact", "Impact (1–5)", "scale", default=3)


def project(title, description, fields, metric):
    return dict(title=title, description=description, fields=[NAME, OWNER, *fields, NOTES], metric=metric)


PROJECTS = {
    52: project("Enterprise Policy Lifecycle Management System", "Track corporate policy versions and review cycles.",
                [field("version", "Policy version"), field("stage", "Lifecycle stage", "select", ("Draft", "Review", "Approved", "Retired")), DATE], "review"),
}

# Additional workflow fields
PROJECTS[52]["fields"].extend([
    field('approver', 'Approver', 'text', (), ''),
    field('change', 'Change summary', 'long', (), ''),
    field('approved_on', 'Approval date', 'date', (), ''),
])
