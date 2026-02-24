# Project Sovereign Alpha by AgenThink: Universal Compute Broker
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.

import subprocess
import json
import datetime
import uuid

# --- Universal Compute Schema (UCS) --- #
# This schema is designed to be a standardized, extensible format for describing compute resources.
# It can be used by any marketplace or orchestration tool to understand and consume compute availability.
UCS_VERSION = "1.0"

def create_ucs_payload(gpus):
    """Creates a UCS-compliant JSON payload from a list of GPU dictionaries."""
    return {
        "ucs_version": UCS_VERSION,
        "event_id": str(uuid.uuid4()),
        "timestamp_utc": datetime.datetime.utcnow().isoformat(),
        "provider": {
            "name": "Self-Hosted (Project Sovereign Alpha)",
            "region": "user-defined" # Users should configure their region
        },
        "resources": [
            {
                "type": "gpu",
                "model": gpu.get("name", "unknown"),
                "uuid": gpu.get("uuid", "unknown"),
                "memory_total_mb": gpu.get("memory.total", 0),
                "utilization_percent": gpu.get("utilization.gpu", 0)
            } for gpu in gpus
        ]
    }

# --- Production-Ready Broker Logic --- #

def get_excess_capacity(threshold_percent=10):
    """Queries nvidia-smi for underutilized GPUs and returns a UCS-compliant JSON string."""
    # This command is more robust, directly querying for the necessary fields in CSV format.
    command = [
        "nvidia-smi",
        "--query-gpu=name,uuid,memory.total,utilization.gpu",
        "--format=csv,noheader,nounits"
    ]
    
    try:
        # Execute the command
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        output = result.stdout.strip()
        
        # Process the CSV output
        available_gpus = []
        for line in output.split("\n"):
            try:
                name, gpu_uuid, memory_total, utilization_gpu = line.split(", ")
                utilization = int(utilization_gpu)
                
                # Check if the GPU is below the utilization threshold
                if utilization < threshold_percent:
                    available_gpus.append({
                        "name": name,
                        "uuid": gpu_uuid,
                        "memory.total": int(memory_total),
                        "utilization.gpu": utilization
                    })
            except ValueError:
                # Handle cases where a line might be malformed
                print(f"Warning: Could not parse nvidia-smi output line: {line}")
                continue

        # Create the final UCS payload
        ucs_payload = create_ucs_payload(available_gpus)
        return json.dumps(ucs_payload, indent=2)

    except (subprocess.CalledProcessError, FileNotFoundError):
        # This error is critical for the broker. We return a valid UCS error payload.
        error_payload = create_ucs_payload([])
        error_payload["error"] = {
            "code": "NVIDIA_SMI_NOT_FOUND",
            "message": "The nvidia-smi command was not found. Please ensure NVIDIA drivers are installed correctly."
        }
        return json.dumps(error_payload, indent=2)
    except Exception as e:
        # Catch any other unexpected errors
        error_payload = create_ucs_payload([])
        error_payload["error"] = {
            "code": "UNKNOWN_BROKER_ERROR",
            "message": str(e)
        }
        return json.dumps(error_payload, indent=2)

# --- Main Execution --- #
if __name__ == "__main__":
    print("--- AgenThink Universal Compute Broker --- ")
    print("Querying for idle GPUs (Utilization < 10%)...")
    
    # Get the UCS-compliant JSON feed
    excess_capacity_feed = get_excess_capacity()
    
    # Print the standardized feed
    print("\n--- Universal Compute Schema (UCS) Feed ---")
    print(excess_capacity_feed)
    print("-----------------------------------------")
    
    # You can now send this JSON feed to any marketplace or orchestration tool.
    # Example: In a real application, you would POST this to the AgenThink Sovereign Token Exchange.
