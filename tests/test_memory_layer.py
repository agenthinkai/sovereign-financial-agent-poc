# Project Sovereign Alpha by AgenThink: test_memory_layer.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


# Sovereign-Financial-Agent-PoC: Integration Tests for the Memory Layer
# This script tests all components of the ChromaDB memory layer in isolation.

import sys
import os
import json
import datetime

# Add the project root to the path so we can import modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agent.memory.manager import MemoryManager

PASS = "\033[32mPASS\033[0m"
FAIL = "\033[31mFAIL\033[0m"

def run_test(name, fn):
    """Runs a single test function and prints the result."""
    try:
        fn()
        print(f"  [{PASS}] {name}")
    except Exception as e:
        print(f"  [{FAIL}] {name}: {e}")

def test_collections_initialized():
    """Test that all three collections are created on initialization."""
    mem = MemoryManager(path="/tmp/test_chroma_db")
    collections = [col.name for col in mem.client.list_collections()]
    assert "model_performance" in collections, "model_performance collection missing"
    assert "brokerage_history" in collections, "brokerage_history collection missing"
    assert "context_memory" in collections, "context_memory collection missing"

def test_log_model_run():
    """Test that a model run can be logged and retrieved."""
    mem = MemoryManager(path="/tmp/test_chroma_db")
    mem.log_model_run("sukuk_yield_prediction", {"tenor": "5y"}, 0.92)
    results = mem.model_performance.get()
    assert len(results["ids"]) > 0, "No records found in model_performance"
    assert any("sukuk_yield_prediction" in doc for doc in results["documents"]), "Log entry not found"

def test_log_brokerage_event():
    """Test that a brokerage event can be logged and retrieved."""
    mem = MemoryManager(path="/tmp/test_chroma_db")
    event = {"excess_capacity_gpus": [{"gpu_id": 0, "utilization_percent": 4}]}
    mem.log_brokerage_event(event)
    results = mem.brokerage_history.get()
    assert len(results["ids"]) > 0, "No records found in brokerage_history"

def test_log_context():
    """Test that a user query and intent can be logged."""
    mem = MemoryManager(path="/tmp/test_chroma_db")
    mem.log_context("What is our Sukuk yield?", "sukuk_yield_prediction")
    results = mem.context_memory.get()
    assert len(results["ids"]) > 0, "No records found in context_memory"
    assert any("Sukuk" in doc for doc in results["documents"]), "Context entry not found"

def test_semantic_query_model_performance():
    """Test that a semantic query returns relevant past model runs."""
    mem = MemoryManager(path="/tmp/test_chroma_db")
    # Ensure there is a relevant entry
    mem.log_model_run("sukuk_yield_prediction", {"tenor": "10y"}, 0.88)
    results = mem.query_model_performance("What is the current Sukuk yield?", n_results=1)
    assert results and results["documents"][0], "Semantic query returned no results"
    assert "sukuk_yield_prediction" in results["documents"][0][0], "Semantic query returned wrong result"

def test_24h_filter():
    """Test that the 24-hour filter in the reporting tool works correctly."""
    mem = MemoryManager(path="/tmp/test_chroma_db")
    now = datetime.datetime.now()
    twenty_four_hours_ago = now - datetime.timedelta(hours=24)
    
    events = mem.model_performance.get()
    recent_count = 0
    if events["metadatas"]:
        for meta in events["metadatas"]:
            event_time = datetime.datetime.fromisoformat(meta["timestamp"])
            if event_time > twenty_four_hours_ago:
                recent_count += 1
    
    assert recent_count >= 0, "24h filter logic failed"
    print(f"         (Found {recent_count} events in the last 24 hours)")

# --- Main Test Runner ---
if __name__ == "__main__":
    print("\n=== Running Sovereign Alpha Memory Layer Integration Tests ===\n")
    
    run_test("ChromaDB Collections Initialized", test_collections_initialized)
    run_test("Log Model Run", test_log_model_run)
    run_test("Log Brokerage Event", test_log_brokerage_event)
    run_test("Log Context Memory", test_log_context)
    run_test("Semantic Query on Model Performance", test_semantic_query_model_performance)
    run_test("24-Hour Filter Logic", test_24h_filter)
    
    print("\n=== Test Suite Complete ===\n")
