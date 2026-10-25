# Finding things, organising them, permissions and deletes

Every SciSketch tool acts as one user and only within what their connector permission allows. A tool refused for a missing permission: say which permission and stop that part; never work around it.

## Finding what exists (call these before building)

| Tool | Permission | Does |
| :--- | :--- | :--- |
| `whoami` | `profile:read` | confirms the connection, plan limits, and `availableTools` (what this token can call right now) |
| `list_sketches` | `sketch:read` | the user's illustrations and posters (check whether the one asked for already exists) |
| `list_shared_sketches` | `sketch:read` | sketches other people shared with the user (directly, via an organisation, or a folder) |
| `get_sketch`, `get_sketch_outline`, `list_nodes` | `sketch:read` | details; the outline gives slides or sections, ids and the `etag`; `list_nodes` gives objects with ids, positions, sizes, colours, text |
| `list_folders` | `sketch:read` | the user's folders |
| `list_datasets`, `get_dataset_columns` | `dataset:read` | datasets and their column types (number or category) |
| `list_graphs`, `get_graph` | `graph:read` | graphs in a sketch; one graph's chart type, axes, grouping, filters and style |
| `list_uploads` | `library:read` | the user's uploaded images (logos, photos, QR codes, image notes) |
| `search_templates` | `library:read` | the published template gallery (posters and illustrations) |
| `list_proteins` | `library:read` | saved protein structures |
| `get_export_status` | `export:create` | status of an export the user started in the app (PENDING, RUNNING, COMPLETED, FAILED); no download link is returned |

Exports cannot be created through the tools: tell the user to use Export in the editor.

## Organising

| Tool | Does |
| :--- | :--- |
| `create_sketch` | new empty illustration or poster (`kind`, `name`, optional `folderId`) |
| `create_sketch_from_template` | copy a template (`templateId` from `search_templates`) into a new sketch |
| `rename_sketch` | rename (names are 1-120 characters) |
| `create_folder`, `rename_folder` | folders for organising sketches |
| `move_sketch` | into a folder, or to the top level when `folderId` is omitted |

Put figure helpers (for example an illustration that feeds a poster) in the same folder as the main sketch.

## Permissions (a connector token holds a set of these)

`profile:read`, `library:read`, `sketch:read` / `sketch:write` / `sketch:delete`, `dataset:read` / `dataset:write` / `dataset:delete`, `graph:read` / `graph:write` / `graph:delete`, `export:create`, `notes:capture` / `notes:read` / `notes:write` / `notes:delete`. The delete permissions are separate and normally off. Sharing, publishing, organisation, cloud-export and account changes are never available to tools.

## Deleting

`delete_sketch`, `delete_folder` (its sketches move to the top level), `delete_graph`, `delete_dataset`, `delete_protein`, `remove_slide`, `remove_nodes`, `remove_poster_node`, `delete_revision`, `delete_note`, `delete_notebook` are permanent. Use one only when the user asked for that exact item, and pass the exact name or title the tool asks for (`confirmName`, `confirmTitle`). Without the delete permission, fix a layout by moving or resizing instead (move an unwanted object off the canvas with `update_nodes`) and tell the user what to remove by hand.
