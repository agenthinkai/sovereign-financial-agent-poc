# Project Sovereign Alpha by AgenThink: manager.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


# Sovereign-Financial-Agent-PoC: ChromaDB Memory Manager
# This script initializes and manages the ChromaDB instance and its collections.

import chromadb
import json
import datetime

class MemoryManager:
    def __init__(self, path="/home/ubuntu/Sovereign-Financial-Agent-PoC/agent/memory/db"):
        """Initializes the ChromaDB client and collections."""
        self.client = chromadb.PersistentClient(path=path)
        
        # Create the three required collections
        self.model_performance = self.client.get_or_create_collection(name="model_performance")
        self.brokerage_history = self.client.get_or_create_collection(name="brokerage_history")
        self.context_memory = self.client.get_or_create_collection(name="context_memory")
        
        print("ChromaDB Memory Manager initialized.")
        print(f"Collections: {[col.name for col in self.client.list_collections()]}")

    def _generate_id(self):
        """Generates a unique ID based on the current timestamp."""
        return datetime.datetime.now().isoformat()

    def log_model_run(self, model_name: str, inputs: dict, confidence_score: float):
        """Logs a model execution event to the model_performance collection."""
        doc_id = self._generate_id()
        self.model_performance.add(
            documents=[f"Model {model_name} was run with inputs {json.dumps(inputs)} and resulted in a confidence score of {confidence_score}"],
            metadatas=[{"model_name": model_name, "confidence": confidence_score, "timestamp": doc_id}],
            ids=[doc_id]
        )

    def log_brokerage_event(self, brokerage_data: dict):
        """Logs a compute brokerage event (e.g., excess capacity) to the brokerage_history collection."""
        doc_id = self._generate_id()
        self.brokerage_history.add(
            documents=[json.dumps(brokerage_data)],
            metadatas=[{"event_type": "excess_capacity", "timestamp": doc_id}],
            ids=[doc_id]
        )

    def log_context(self, user_query: str, agent_intent: str):
        """Logs a user query and the agent's interpreted intent to the context_memory collection."""
        doc_id = self._generate_id()
        self.context_memory.add(
            documents=[user_query],
            metadatas=[{"intent": agent_intent, "timestamp": doc_id}],
            ids=[doc_id]
        )

    def query_model_performance(self, query: str, n_results: int = 1):
        """Queries the model_performance collection for relevant past runs."""
        return self.model_performance.query(query_texts=[query], n_results=n_results)

# --- Main Execution (for setup) ---
if __name__ == "__main__":
    memory = MemoryManager()
    print("Successfully created and connected to ChromaDB collections.")
    
    # Example usage (can be commented out)
    # memory.log_model_run("sukuk_yield_prediction", {"tenor": "5y"}, 0.88)
    # memory.log_brokerage_event({"excess_capacity_gpus": [{"gpu_id": 1, "utilization_percent": 5}]})
    # memory.log_context("What is our current Sukuk yield?", "query_sukuk_yield")
