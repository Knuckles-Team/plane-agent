"""What Plane provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Read and manage Plane projects: work items, cycles, modules, milestones, epics, initiatives, pages and their comments.",
    asks=(
        "Which work items in the Website project are still open, and who has them?",
        "Create a work item 'Fix login redirect' in the Website project and add it to the current cycle.",
        "Show me the comments and activity on work item WEB-42.",
    ),
    example=ProfileExample(
        tool="plane_list_projects",
        arguments={},
        text="Returns the projects of your workspace; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Workspace and people",
            can_do="Read the workspace, its features, the current user, and the workspace and project members.",
            tools=(
                "plane_get_me", "plane_get_workspace", "plane_get_workspace_*", "plane_update_workspace_features",
                "plane_list_users", "plane_get_project_members",
            ),
        ),
        ProfilePurpose(
            purpose="Projects",
            can_do="List, read and delete projects, read or change their features and read their work log summary.",
            tools=(
                "plane_list_projects", "plane_retrieve_project", "plane_delete_project",
                "plane_get_project_features", "plane_update_project_features", "plane_get_project_worklog_summary",
            ),
        ),
        ProfilePurpose(
            purpose="Work items",
            can_do="List, read, create, update and delete work items, including by identifier such as WEB-42.",
            tools=(
                "plane_list_work_items", "plane_create_work_item", "plane_retrieve_work_item",
                "plane_update_work_item", "plane_delete_work_item", "plane_retrieve_work_item_by_identifier",
            ),
        ),
        ProfilePurpose(
            purpose="Search",
            can_do="Search work items across the workspace, with simple or advanced filters.",
            tools=("plane_search_work_items", "plane_advanced_search_work_items"),
        ),
        ProfilePurpose(
            purpose="Comments",
            can_do="List, read, create, update and delete comments on a work item.",
            tools=("plane_*_work_item_comment*",),
        ),
        ProfilePurpose(
            purpose="Links and relations",
            can_do="Attach links to work items and relate work items to each other.",
            tools=("plane_*_work_item_link*", "plane_*_work_item_relation*"),
        ),
        ProfilePurpose(
            purpose="Activity and work logs",
            can_do="Read a work item's activity history and record or edit time logged against it.",
            tools=("plane_*_work_item_activit*", "plane_*_work_log*"),
        ),
        ProfilePurpose(
            purpose="Work item types and properties",
            can_do="Manage work item types and the custom properties on them.",
            tools=("plane_*_work_item_type*", "plane_*_work_item_propert*"),
        ),
        ProfilePurpose(
            purpose="States and labels",
            can_do="Manage the workflow states and labels of a project.",
            tools=("plane_*_state", "plane_list_states", "plane_*_label", "plane_list_labels"),
        ),
        ProfilePurpose(
            purpose="Cycles",
            can_do="Manage cycles, add, remove or transfer their work items and list archived cycles.",
            tools=("plane_*_cycle", "plane_list_*cycle*", "plane_transfer_cycle_work_items"),
        ),
        ProfilePurpose(
            purpose="Modules",
            can_do="Manage modules, add or remove their work items, and archive or restore them.",
            tools=("plane_*_module*",),
        ),
        ProfilePurpose(
            purpose="Milestones",
            can_do="Manage milestones and the work items assigned to them.",
            tools=("plane_*_milestone*",),
        ),
        ProfilePurpose(
            purpose="Epics",
            can_do="List, read, create, update and delete epics.",
            tools=("plane_*_epic*",),
        ),
        ProfilePurpose(
            purpose="Initiatives",
            can_do="List, read, create, update and delete workspace initiatives.",
            tools=("plane_*_initiative*",),
        ),
        ProfilePurpose(
            purpose="Intake",
            can_do="Manage the work items submitted to a project's intake queue.",
            tools=("plane_*_intake_work_item*",),
        ),
        ProfilePurpose(
            purpose="Pages",
            can_do="Create and read project pages.",
            tools=("plane_*_project_page",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load projects, work items and cycles into the knowledge graph.",
            tools=("plane_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="PLANE_API_KEY",
            required=True,
            meaning="A Plane API token from your profile settings.",
            example="plane_api_xxxxxxxx",
        ),
        ProfileSetting(
            name="PLANE_WORKSPACE_SLUG",
            required=True,
            meaning="The workspace name as it appears in your Plane address.",
            example="my-workspace",
        ),
        ProfileSetting(
            name="PLANE_BASE_URL",
            required=False,
            meaning="Address of a self-hosted Plane server (Plane cloud by default).",
            example="https://plane.example.com",
        ),
        ProfileSetting(
            name="PLANE_TLS_PROFILE",
            required=False,
            meaning="Name of the TLS profile used to verify the server certificate.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Plane",
    profile=PROFILE,
    dashboard=DashboardCard(widget_type="plane", name="Plane", category="Productivity", icon="kanban", env_prefix="PLANE"),
)
