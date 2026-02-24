# Project Sovereign Alpha by AgenThink: supervisor_enhanced.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


# Sovereign-Financial-Agent-PoC: Enhanced Supervisor Agent
# This agent uses a ChromaDB memory layer to understand user requests, provide context-aware responses, and route them to the appropriate skill or model.

import chromadb
import json

# Import the memory manager and other components
from memory.manager import MemoryManager
from ..skills.compute_broker.broker import get_excess_capacity
from ..skills.stc_sambanova_inference.inference import run_sovereign_inference
from ..gateway.core42_gateway import request_gpu_capacity
from ..gateway.stc_sccc_gateway import get_elastic_compute_tiers

class SupervisorAgent:
    def __init__(self):
        """Initializes the agent, its memory, and knowledge base."""
        self.memory = MemoryManager()
        self.skills_collection = self.memory.client.get_or_create_collection(name="sovereign_agent_skills")
        self._populate_knowledge_base()

    def _populate_knowledge_base(self):
        """Populates the ChromaDB collection with documents describing the agent's capabilities."""
        # Avoid re-populating if already done
        if self.skills_collection.count() > 0:
            print("Knowledge base already populated.")
            return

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
        metadatas = [{"skill": name} for name in ["sukuk_yield_prediction", "compute_broker", "fraud_detection", "sccc_gateway", "core42_gateway", "churn_prediction", "branch_liquidity", "sentiment_analysis", "credit_scoring"]]
        ids = [f"id_{i}" for i in range(len(documents))]
        self.skills_collection.add(documents=documents, metadatas=metadatas, ids=ids)
        print("ChromaDB knowledge base populated.")

    def route_request(self, query: str):
        """Uses ChromaDB to find the most relevant skill for a given user query."""
        results = self.skills_collection.query(query_texts=[query], n_results=1)
        if not results or not results["metadatas"][0]:
            return "unknown_skill", None
        best_match = results["metadatas"][0][0]
        return best_match.get("skill"), results["documents"][0][0]

    def execute_skill(self, skill_name: str, query: str, context: str):
        """Executes the appropriate function based on the routed skill name, with memory lookup."""
        print(f"\n>>> Executing skill: {skill_name} for query: [34m\"{query}\"[0m")
        self.memory.log_context(user_query=query, agent_intent=skill_name)

        # Semantic Routing Logic: Check memory before executing
        if skill_name == "sukuk_yield_prediction":
            past_runs = self.memory.query_model_performance(query=query, n_results=1)
            if past_runs and past_runs["documents"][0]:
                print("--- Found Relevant Past Run in Memory ---")
                print(past_runs["documents"][0][0])
                print("-----------------------------------------")

        # Execute the skill
        if skill_name == "compute_broker":
            result = get_excess_capacity()
        elif skill_name == "fraud_detection":
            result = run_sovereign_inference(prompt=f"Analyze for fraud: {query}")
        elif skill_name == "sccc_gateway":
            result = get_elastic_compute_tiers()
        elif skill_name == "core42_gateway":
            model = "h100" if "h100" in query.lower() else "gpu"
            result = request_gpu_capacity(model=model, replicas=1)
        elif skill_name in ["sukuk_yield_prediction", "churn_prediction", "branch_liquidity", "sentiment_analysis", "credit_scoring"]:
            confidence = 0.95 # Simulated confidence
            self.memory.log_model_run(skill_name, {"query": query}, confidence)
            result = {"status": "Acknowledged", "info": f"The AutoML model script [32m{skill_name}.py[0m would be triggered. Confidence: {confidence}"}
        else:
            result = {"error": "Skill not implemented"}
        
        print("--- Skill Result ---")
        print(json.dumps(result, indent=2))
        print("--------------------")

    def start(self):
        """Starts the main execution loop for the agent."""
        print("\n--- Sovereign Financial Agent (Enhanced) is active ---")
        print("Enter your request, or type 'exit' to quit.")
        while True:
            user_query = input("\nUser Request: ")
            if user_query.lower() == 'exit':
                break
            routed_skill, context = self.route_request(user_query)
            if routed_skill == "unknown_skill":
                print("Could not determine the appropriate skill for your request.")
                continue
            print(f"--- Routing request to skill: [32m{routed_skill}[0m (Context: [33m'{context}'[0m)")
            self.execute_skill(routed_skill, user_query, context)

if __name__ == "__main__":
    agent = SupervisorAgent()
    agent.start()
