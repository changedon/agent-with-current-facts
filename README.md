# agent-with-current-facts

[![agent](https://github.com/changedon/agent-with-current-facts/actions/workflows/agent.yml/badge.svg)](https://github.com/changedon/agent-with-current-facts/actions/workflows/agent.yml)

Asked for a policy rate or the retirement date of a model, an LLM answers with what it learned in training. This LangChain agent looks the value up first, and its answer carries the date and the page of the source.

[![Use this template](https://img.shields.io/badge/Use_this_template-1f883d)](https://github.com/changedon/agent-with-current-facts/generate)

## Set up

1. Click **Use this template**, then **Create a new repository**.
2. In `agent.py`, set your question and the tools it needs. [The list of tools](https://github.com/changedon/changedon/blob/main/docs/mcp.md#tools).
3. Run it with a local model served by [Ollama](https://ollama.com):

```sh
ollama pull qwen3:1.7b
pip install -r requirements.txt
python agent.py "Is 4.00 percent still the ECB deposit facility rate?"
```

The workflow does the same on a GitHub runner, so it needs no secret. The model is small (1.4 GB) and shows the lookup at work. Put a larger one in `MODEL` for real questions.

## With the model you already use

Install its LangChain package and name it `provider:model`, for example with `langchain-openai` and `OPENAI_API_KEY` set:

```sh
MODEL=openai:<model> python agent.py
```

The tools come from [`langchain-changedon`](https://pypi.org/project/langchain-changedon/).

## Source

The data comes from [changedon.com](https://changedon.com), which keeps every version of public registers and dates each change. Its calls need no API key and are limited to 1,000 per hour per IP address. Client, API description and other recipes: [changedon/changedon](https://github.com/changedon/changedon).

MIT licence.
