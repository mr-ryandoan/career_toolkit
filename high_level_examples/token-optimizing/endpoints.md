# Mock Mail API endpoints

Generated from `api-spec.json`. Do not edit by hand.
Spec version: 1.0.0
Module paths are relative to `generated_code`.

## Messages

| Method | Path | operationId | Module | Summary |
|---|---|---|---|---|
| GET | `/v1/messages` | `list_messages` | `messages.list_messages` | List Messages |
| POST | `/v1/messages` | `send_message` | `messages.send_message` | Send Message |
| GET | `/v1/messages/{message_id}` | `get_message` | `messages.get_message` | Get Message |
| DELETE | `/v1/messages/{message_id}` | `delete_message` | `messages.delete_message` | Delete Message |

## Labels

| Method | Path | operationId | Module | Summary |
|---|---|---|---|---|
| GET | `/v1/labels` | `list_labels` | `labels.list_labels` | List Labels |
