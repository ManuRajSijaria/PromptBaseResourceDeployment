# PromptBasedAutomatedAgileAgenticWorkflow

Agentic workflow to convert a natural-language problem statement into AWS infrastructure, using LangGraph + multiple LLM nodes, Terraform, and CI/CD.

## High-level flow

1. User submits a prompt (problem statement).
2. LangGraph pipeline:
   - `parser_node` normalizes prompt.
   - Rank + synthesize resource graph (future nodes).
   - `tfgen_node` generates Terraform + helper code.
   - `sharul_node` lint + modularize Terraform.
   - MCP context (`mcp/org-context.json`) injects org settings.
   - `shrekanth_node` final check + upload artifacts to S3 + trigger CI.
3. CI/CD (`.github/workflows/terraform.yml`) runs plan/apply in dev (auto) and supports gated promotion.

## Structure

- `mcp/` – org-specific metadata and policies.
- `langgraph/` – flow definition and node implementations.
- `infra/terraform/` – multi-module Terraform.
- `infra/serverless/` – optional serverless deployment example.
- `src/` – lambda handlers, tests.
- `.github/workflows/` – CI pipeline.

## Getting started

1. Create S3 bucket for Terraform backend and artifact storage.
2. Update:
   - `infra/terraform/backend.tf` (bucket, key, region).
   - `mcp/org-context.json` (your org details).
   - `terraform.yml` (deploy role ARN).
3. Run locally:
   ```bash
   cd infra/terraform
   terraform init
   terraform plan
   terraform apply
