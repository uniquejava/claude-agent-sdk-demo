## Prerequisite
1. Coding Plan or LM Studio

## uv init claude-agent-sdk-demo

```sh
mkdir ~/code/ide/claude-agent-sdk-demo
cd ~/code/ide/claude-agent-sdk-demo
uv init --bare
uv python pin 3.13
uv add python-dotenv claude-agent-sdk

# startup lm studio server
lms server start --port 1234

lms ls

You have 3 models, taking up 51.27 GB of disk space.

LLM                                  PARAMS    ARCH          SIZE        DEVICE
google/gemma-4-e4b (1 variant)       7.5B      gemma4        6.33 GB     Local
qwen/qwen3-coder-next (1 variant)    80B       qwen3_next    44.86 GB    Local     ✓ LOADED

EMBEDDING                               PARAMS    ARCH          SIZE        DEVICE
text-embedding-nomic-embed-text-v1.5              Nomic BERT    84.11 MB    Local
```

## Copy .env and run

```shell
cp .env.example
uv run main.py
```