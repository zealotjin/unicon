import sys
import asyncio
from server import store_context, retrieve_context, delete_context

def test_sync():
    print("Running SYNC tests...")
    
    # 1. Store
    print("1. Testing store_context...")
    try:
        res = store_context(raw_value="sync_memory", tags=["sync_tag"])
        print(f"Store result: {res}")
    except Exception as e:
        print(f"Store failed: {e}")
        return

    # 2. Retrieve
    print("2. Testing retrieve_context...")
    try:
        res = retrieve_context(search_tags=["sync_tag"])
        print(f"Retrieve result: {res}")
        if "sync_memory" in res:
            print("Retrieve passed!")
        else:
            print("Retrieve failed: Item not found")
    except Exception as e:
        print(f"Retrieve failed: {e}")

    # 3. Delete
    print("3. Testing delete_context...")
    try:
        # We need the ID. The first store was ID 1, this one should be ID 2 (if DB persisted) or 1 (if recreated).
        # Let's try deleting 1 and 2.
        res1 = delete_context(1)
        res2 = delete_context(2)
        print(f"Delete 1: {res1}")
        print(f"Delete 2: {res2}")
    except Exception as e:
        print(f"Delete failed: {e}")

if __name__ == "__main__":
    test_sync()
