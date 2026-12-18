# Inside Round v1

Deal-by-deal private investing for corporate professionals: a gamified investor app plus an automated back office (investor relations, bookkeeping, compliance, fund administration, legal documents), routed by a small mixture-of-experts model.

All companies, deals and investor data are simulated. Regulatory and pricing facts link to their sources inside the app (Research view).

## Layout
- `app/` static web app (open `index.html`; no build step). Views: Today, Deal room, Portfolio, Ask, Autopilot, Venture IQ, Model lab, Research.
- `model/` IR-MoE-6 router: `gen_data.py` (synthetic questions, 24 intents), `train_moe.py` (numpy MoE, 6 experts, top-2 gating). Writes `app/moe-weights.json` (int8).
- `slm/` path to a generative model: grounded distillation, LoRA expert fine-tunes on Qwen2.5-1.5B, `mergekit-moe.yml` to merge into IR-MoE-6x1.5B, vLLM eval. Not run here (needs a GPU).

## Reproduce
```
python3 model/gen_data.py && python3 model/train_moe.py
cd app && python3 -m http.server 8000
```

## Results (held-out phrasing templates)
Intent accuracy 87.3% dense / 83.1% top-2 served; routing 84.2%; 157,344 params, ~56,544 active per question; ~10 s CPU training. Synthetic data overstates real-world accuracy.
