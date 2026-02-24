# Project Sovereign Alpha by AgenThink: supervisor.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


# Sovereign-Financial-Agent-PoC: Supervisor Agent
# This agent uses a ChromaDB memory layer to understand user requests and route them to the appropriate skill or model.

import chromadb
import json

# Import the functions from our skills and gateways
# Note: In a real application, these would be imported as a library or via a more robust plugin system.
from ..skills.compute_broker.broker import get_excess_capacity
from ..skills.stc_sambanova_inference.inference import run_sovereign_inference
from ..gateway.core42_gateway import request_gpu_capacity
from ..gateway.stc_sccc_gateway import get_elastic_compute_tiers

# --- ChromaDB Memory Setup ---
client = chromadb.Client() # In-memory client for simplicity
# For persistence, use: chromadb.PersistentClient(path="/path/to/db")
collection = client.get_or_create_collection(name="sovereign_agent_skills")

# --- Knowledge Population ---
def populate_knowledge_base():
    """Populates the ChromaDB collection with documents describing the agent's capabilities."""
    documents = [
        "Analyze Sukuk (Islamic bond) yield predictions and market trends.",
        "Find idle, unused, or available H100, A100, or general GPU compute capacity for processing.",
        "Detect fraudulent financial transactions using sovereign AI models.",
        "Query available elastic compute tiers from the STC SCCC cloud.",
        "Request new sovereign GPU capacity from the Core42 Compass API.",
        "Predict customer churn and identify at-risk customers.",
        "Forecast liquidity requirements for bank branches.",
        "Analyze customer sentiment from feedback and social media.",
        "Score credit risk for customers based on Islamic finance principles."
    ]
    
    metadatas = [
        {"skill": "sukuk_yield_prediction"},
        {"skill": "compute_broker"},
        {"skill": "fraud_detection"},
        {"skill": "sccc_gateway"},
        {"skill": "core42_gateway"},
        {"skill": "churn_prediction"},
        {"skill": "branch_liquidity"},
        {"skill": "sentiment_analysis"},
        {"skill": "credit_scoring"}
    ]
    
    ids = [f"id_{i}" for i in range(len(documents))]
    
    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )
    print("ChromaDB knowledge base populated.")

# --- Request Routing ---
def route_request(query: str):
    """Uses ChromaDB to find the most relevant skill for a given user query."""
    results = collection.query(
        query_texts=[query],
        n_results=1
    )
    
    if not results or not results["metadatas"][0]:
        return "unknown_skill", None
        
    best_match = results["metadatas"][0][0]
    return best_match.get("skill"), results["documents"][0][0]

# --- Skill Execution (Simulated) ---
def execute_skill(skill_name: str, query: str):
    """Executes the appropriate function based on the routed skill name."""
    print(f"\n>>> Executing skill: {skill_name} for query: [34m\"{query}\"[0m")
    
    if skill_name == "compute_broker":
        result = get_excess_capacity()
    elif skill_name == "fraud_detection":
        result = run_sovereign_inference(prompt=f"Analyze for fraud: {query}")
    elif skill_name == "sccc_gateway":
        result = get_elastic_compute_tiers()
    elif skill_name == "core42_gateway":
        # Simple parsing to extract model type from query
        model = "h100" if "h100" in query.lower() else "gpu"
        result = request_gpu_capacity(model=model, replicas=1)
    elif skill_name in ["sukuk_yield_prediction", "churn_prediction", "branch_liquidity", "sentiment_analysis", "credit_scoring"]:
        result = {"status": "Acknowledged", "info": f"The AutoML model script [32m{skill_name}.py[0m would be triggered for this request."} 
    else:
        result = {"error": "Skill not implemented"}
        
    print("--- Skill Result ---")
    print(json.dumps(result, indent=2))
    print("--------------------")

# --- Main Execution Loop ---
if __name__ == "__main__":
    populate_knowledge_base()
    
    print("\n--- Sovereign Financial Agent is active ---")
    print("Enter your request, or type 'exit' to quit.")

    while True:
        user_query = input("\nUser Request: ")
        if user_query.lower() == 'exit':
            break
            
        routed_skill, context = route_request(user_query)
        
        if routed_skill == "unknown_skill":
            print("Could not determine the appropriate skill for your request.")
            continue
            
        print(f"--- Routing request to skill: [32m{routed_skill}[0m (Context: [33m'{context}'[0m)")
        execute_skill(routed_skill, user_query)
