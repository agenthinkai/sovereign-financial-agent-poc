<!-- Project Sovereign Alpha by AgenThink: SKILL.md -->
<!-- This file is part of a free open-source infrastructure tool from AgenThink. -->
<!-- Visit us at https://www.agenthink.com for more information. -->



# OpenClaw Skill: Compute Broker

**Role:** Sovereign Compute Broker

**Task:** To identify and report on available, underutilized GPU resources within the sovereign cloud environment. This skill acts as a decentralized brokerage engine, allowing agents to discover and potentially claim excess compute capacity.

## Description

This skill queries the local NVIDIA GPU hardware using the `nvidia-smi` command-line tool. It parses the output to identify GPUs with a utilization rate of less than 10%, which are considered to have "Excess Capacity."

The skill then formats this information into a structured JSON feed, making it programmatically accessible for other agents or supervisor systems to consume. This enables a dynamic and efficient allocation of sovereign compute resources based on real-time availability.

## Inputs

- **Threshold (integer, optional):** The utilization percentage below which a GPU is considered to have excess capacity. Defaults to `10`.

## Outputs

- **JSON Feed (string):** A JSON object containing a list of available GPUs. Each GPU object in the list includes:
    - `gpu_id`: The index of the GPU.
    - `uuid`: The universally unique identifier of the GPU.
    - `utilization_percent`: The current GPU utilization percentage.
    - `memory_total_mb`: Total available GPU memory in MB.
    - `memory_free_mb`: Currently free GPU memory in MB.

### Example Output:

```json
{
  "excess_capacity_gpus": [
    {
      "gpu_id": 0,
      "uuid": "GPU-a1b2c3d4-e5f6-a7b8-c9d0-e1f2a3b4c5d6",
      "utilization_percent": 5,
      "memory_total_mb": 81920,
      "memory_free_mb": 75432
    },
    {
      "gpu_id": 2,
      "uuid": "GPU-f6e5d4c3-b2a1-f0e9-d8c7-b6a5b4c3d2e1",
      "utilization_percent": 2,
      "memory_total_mb": 81920,
      "memory_free_mb": 80123
    }
  ]
}
```

## Tool Usage

This skill primarily uses the `shell` tool to execute the `nvidia-smi` command.

- **Command:** `nvidia-smi --query-gpu=index,uuid,utilization.gpu,memory.total,memory.free --format=csv,noheader,nounits`
- **Action:** The output of this command is parsed line-by-line to extract the status of each GPU.
- **Logic:** The skill iterates through the parsed data, filters for GPUs meeting the utilization threshold, and constructs the final JSON output.
