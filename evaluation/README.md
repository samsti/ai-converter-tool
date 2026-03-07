# Evaluation — Promptfoo Unit Conversion Tests

This folder contains [Promptfoo](https://www.promptfoo.dev/) evaluation configs for testing Ollama LLMs on unit conversion tasks.

## Prerequisites

### 1. Install Promptfoo

```bash
npm install -g promptfoo
```

### 2. Pull all required Ollama models

```bash
ollama pull llama3.2
ollama pull mistral
ollama pull gemma2
ollama pull phi3
ollama pull qwen2.5
ollama pull deepseek-r1
```

Make sure the Ollama server is running (`ollama serve`) before executing any evaluations.

## Running evaluations

### Run a single config

```bash
promptfoo eval --config config_weight.yaml
promptfoo eval --config config_temperature.yaml
promptfoo eval --config config_distance.yaml
promptfoo eval --config config_speed.yaml
promptfoo eval --config config_volume.yaml
promptfoo eval --config config_currency.yaml
```

### Run all configs in sequence

```bash
for config in config_weight.yaml config_temperature.yaml config_distance.yaml config_speed.yaml config_volume.yaml config_currency.yaml; do promptfoo eval --config "$config"; done
```

### View results in the browser

```bash
promptfoo view
```

## Config overview

| Config file              | Category    | Models tested                   |
|--------------------------|-------------|---------------------------------|
| `config_weight.yaml`     | kg ↔ lbs    | llama3.2, mistral               |
| `config_temperature.yaml`| °C ↔ °F     | gemma2, phi3                    |
| `config_distance.yaml`   | m ↔ ft      | llama3.2, qwen2.5               |
| `config_speed.yaml`      | mph ↔ km/h  | mistral, deepseek-r1            |
| `config_volume.yaml`     | gal ↔ L     | phi3, qwen2.5                   |
| `config_currency.yaml`   | USD ↔ EUR   | gemma2, deepseek-r1             |

Every model is tested in at least two config files. Each test case includes an `icontains` assertion on the expected numeric value and an `llm-rubric` assertion that grades the correctness and clarity of the full response.

## Prompt

All configs share the same system prompt defined in `prompts/conversion_prompt.yaml`. It instructs the model to act as a unit conversion assistant, use available tools rather than manual calculation, and respond clearly with the converted value and unit.
