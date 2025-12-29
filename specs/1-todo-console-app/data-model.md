# Data Model for Todo In-Memory Python Console Application

## Task Entity

Each task in the application will be represented by a `Task` object.

### Attributes

| Attribute | Type | Description | Constraints |
|---|---|---|---|
| `id` | `int` | Unique identifier for the task. | Auto-generated, positive integer. |
| `title` | `str` | The name of the task. | Required, 1-100 characters, not empty or whitespace. |
| `description` | `str` | Detailed information about the task. | Optional, 0-500 characters. |
| `is_complete` | `bool` | The completion state of the task. | Default: `False`. |
| `created_at` | `datetime` | The timestamp of when the task was created. | Auto-generated. |

### State Transitions

A task has a simple lifecycle, primarily managed by the `is_complete` status.

- **Creation**: A task is created with `is_complete` set to `False`.
- **Toggled**: The `is_complete` status can be toggled between `True` and `False`.
- **Deletion**: A task can be deleted from memory at any time.

### Example

```python
import datetime

class Task:
    def __init__(self, id: int, title: str, description: str = ""):
        self.id = id
        self.title = title
        self.description = description
        self.is_complete = False
        self.created_at = datetime.datetime.now()
```
