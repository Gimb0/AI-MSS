from fastapi.testclient import TestClient
import sys
import os
import sqlite3

# Add project root to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend.registry_service import app, init_db, DB_FILE
import backend.registry_service

# Use a test database file
TEST_DB = os.path.abspath("test_models.db")
print(f"DEBUG: TEST_DB path is {TEST_DB}")

# Override global DB_FILE in registry_service module for testing
backend.registry_service.DB_FILE = TEST_DB

# Override global DB_FILE in registry_service module for testing
backend.registry_service.DB_FILE = TEST_DB

client = TestClient(app)

def test_registry_flow():
    print("Starting Registry Service Test...")

    # 1. Clean slate
    # (The db init handles creation, but let's make sure it's empty if we ran before)
    # Actually, let's just delete the file at start to be sure
    # In a real test we might use setup/teardown
    
    # 2. Add a model
    print("Testing Add Model...")
    model_data = {
        "name": "test-model-v1",
        "path": "/path/to/model.onnx",
        "description": "A test model",
        "type": "onnx"
    }
    response = client.post("/models", json=model_data)
    if response.status_code != 200:
        print(f"FAILED: Add model returned {response.status_code}")
        print(response.json())
        exit(1)
    
    created_model = response.json()
    assert created_model["name"] == model_data["name"]
    assert "id" in created_model
    print("PASSED: Add Model")

    # 3. List models
    print("Testing List Models...")
    response = client.get("/models")
    if response.status_code != 200:
        print(f"FAILED: List models returned {response.status_code}")
        exit(1)
        
    models = response.json()
    assert len(models) >= 1
    found = False
    for m in models:
        if m["name"] == "test-model-v1":
            found = True
            break
    
    if found:
        print("PASSED: List Models")
    else:
        print("FAILED: List Models (Model not found)")
        exit(1)

    # 4. Duplicate name test
    print("Testing Duplicate Model Name...")
    response = client.post("/models", json=model_data)
    if response.status_code == 400:
        print("PASSED: Duplicate Name handled correctly")
    else:
        print(f"FAILED: Duplicate Name expected 400, got {response.status_code}")
        exit(1)

    print("ALL TESTS PASSED")

    # Cleanup
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

if __name__ == "__main__":
    # Clean up before start
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)
        
    # Re-init db with new file AFTER cleanup
    print("DEBUG: Calling init_db...")
    backend.registry_service.init_db()

    test_registry_flow()
