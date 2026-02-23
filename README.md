
# API Automation Tool (Starter)

Python-first tool that ingests OpenAPI → generates Excel workbooks, applies global/API-specific rules,
uses local LLM in compile/assist/fuzz modes, runs tests deterministically, normalizes responses, and
compares to baselines with a review workflow.

## Quick start
```bash
pip install -e .[ui]
api-tool ingest --spec specs/user-service.yaml --out workbooks/user_service_tests.xlsx
api-tool rules compile --all --config config/config.yaml
api-tool run --config config/config.yaml --workbook workbooks/user_service_tests.xlsx --env qa
```
