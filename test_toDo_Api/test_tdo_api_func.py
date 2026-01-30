import requests
import json
import uuid

ENPOINT = "https://todo.pixegami.io"

def test_create_and_get_task():
    # Generate a unique task_id so the test is repeatable
    unique_task_id = f"test_task_{uuid.uuid4().hex[:8]}"
    payload = {
        "content": "Test content",
        "user_id": "test_user",
        "task_id": unique_task_id,
        "is_done": False,
    }

    # Log the payload being sent for PUT
    print("\n=== PUT Payload ===")
    print(json.dumps(payload, indent=4))

    # 1️⃣ Create the task via PUT
    create_task_response = requests.put(f"{ENPOINT}/create-task", json=payload)
    assert create_task_response.status_code == 200, \
        f"Expected 200, got {create_task_response.status_code}, Response: {create_task_response.text}"

    create_data = create_task_response.json()
    print("\n=== Create Response ===")
    print(json.dumps(create_data, indent=4))

    # Ensure task_id is returned
    task_id = create_data.get("task", {}).get("task_id")
    assert task_id, f"Task ID not found in response: {create_data}"

    # 2️⃣ Retrieve the same task via GET
    get_task_response = requests.get(f"{ENPOINT}/get-task/{task_id}")
    assert get_task_response.status_code == 200, \
        f"Expected 200, got {get_task_response.status_code}, Response: {get_task_response.text}"

    get_task_data = get_task_response.json()
    print("\n=== GET Response ===")
    print(json.dumps(get_task_data, indent=4))

    # 3️⃣ Validate data integrity
    assert get_task_data["content"] == payload["content"], "Content mismatch"
    assert get_task_data["user_id"] == payload["user_id"], "User ID mismatch"
    assert get_task_data["task_id"] == payload["task_id"], "Task ID mismatch"
    assert get_task_data["is_done"] == payload["is_done"], "is_done status mismatch"
