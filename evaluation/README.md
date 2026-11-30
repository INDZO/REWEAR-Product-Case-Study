# Reproduce the REWEAR evaluation

This folder holds the black-box runner, pre-run protocol, synthetic data, sanitized records and aggregation code. The application repository is private. You can audit the published measures without access to the app or a model key.

```sh
python3 evaluation/summarize.py
```

To reproduce the request run with authorized application access, start a **separate, disposable loopback instance for each lane** using the [technical source](https://github.com/INDZO/REWEAR/tree/portfolio-source). Point SQLite and photo storage at new temporary locations, apply migrations, warm the default U²-NetP model and keep the hosted and private access modes disabled. Use the built-in 20-item demo seed and a fresh empty personal profile. The runner rewrites chat history on the target app.

- Local lane: leave Gemini credentials and free-project confirmation disabled.
- Live lanes: use an already verified billing-disabled Gemini project. Set both text and image model to the lane's model identifier. Leave the alternate-model fallback blank. The measured run allowed no more than 15 reserved provider attempts per lane and four per rolling minute, with 22 seconds between scenario starts where possible. Review the active free allowance before repeating the run.
- Enable no external tools or analytics. The runner refuses redirects and uses only the loopback host. The photo fixtures depict synthetic garments. The model receives no research, account or production data.

```sh
python3 evaluation/run.py \
  --assert-disposable --port 8911 --model local --output /tmp/rewear-local.jsonl
python3 evaluation/run.py \
  --assert-disposable --port 8912 --model gemini-3.5-flash-lite --output /tmp/rewear-35.jsonl
python3 evaluation/run.py \
  --assert-disposable --port 8913 --model gemini-3.1-flash-lite --output /tmp/rewear-31.jsonl
```

The runner writes structured observations, HTTP outcomes, latency and computed checks for each case. It omits raw provider responses, prompts beyond the public fixture definitions, record identifiers and account details. Compare the three files with `python3 evaluation/summarize.py /tmp/rewear-local.jsonl /tmp/rewear-35.jsonl /tmp/rewear-31.jsonl`. The shopping continuity case seeds history with Local Rules to give each model equivalent starting context. Recovery cases use the keyless local lane. They test an explicit offline or manual action after the app reports the live lane is unavailable.

The charts use the checked-in RICE inputs and generated JSON aggregate. Run `python3 evaluation/charts.py` with Pillow installed to regenerate them.
