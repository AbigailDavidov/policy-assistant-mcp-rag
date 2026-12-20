# Policy Assistant with MCP and RAG

A Python prototype for answering questions about fictional expense and procurement policies. Its MCP server exposes two read-only tools. The client can inspect retrieved sources locally or send those sources and a grounding prompt to an LLM.

## Run

Use Python 3.11 or newer in a virtual environment.

```bash
python -m pip install -r requirements.txt
python assistant.py "Travel reimbursement submission" --limit 1
python assistant.py "Travel reimbursement submission" --limit 1 --graph
python eval_retrieval.py
```

For answer generation, set `OPENAI_API_KEY` in your environment and pass a model ID available in your account.

```bash
python assistant.py "What should I submit for travel reimbursement, and who approves an international trip?" --graph --model YOUR_MODEL_ID
```

The model request sends the question and the retrieved fictional excerpts to the selected API. You can also connect an MCP host using your virtual environment's Python executable and the absolute path to `server.py` as its only argument.

## Experiment with one change at a time

1. Add a fictional policy and a tool to list policies referring to a given section. Call the tool from an MCP client and inspect the returned schema and data.
2. Add five paraphrased questions to the eval. Compare lexical search with and without one-hop expansion. Inspect precision as well as missed sources. The graph currently uses explicit citations between sections in a JSON file.
3. If you have an API key, compare two prompts on the same questions and sources. Check whether source IDs exist, whether cited passages support each answer, and whether the model abstains when the answer is missing.
4. Try embeddings as a second retrieval method after measuring the lexical baseline. Keep both methods so you can explain where each helps.

The included eval measures retrieval on four illustrative cases. Answer quality and citation support require a separate evaluation. The graph experiment uses explicit section links and does not require a graph database.
