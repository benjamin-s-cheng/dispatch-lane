# dispatch-lane

A help-desk bot for a desk that is really just me. A message comes in, a classifier names an intent, a policy service says what the draft is allowed to promise, and a responder writes the reply. Outage messages also land in a job table. A worker marks them noted so I don't pretend the bot paged anyone by itself.

```
gateway :8200
  -> classifier :8201
  -> policy     :8202
  -> responder  :8203
worker         polls var/lane.sqlite
```

## One process

```powershell
python -m lane.cli reply "I was charged twice on the April invoice"
python -m lane.cli reply "the status page says the api is down"
python -m lane.cli jobs
```

## Services

```powershell
python scripts/up.py
```

Intents and the allowed language live in `data/policies.json`. Playbooks, tickets, SLA, and message threads are in `docs/architecture.md`.

Python 3.10+, standard library only.

## Framework modules

A FastAPI app lives in `framework_app` next to the stdlib services. Run it with `uvicorn framework_app.main:app` after installing `requirements.txt`. Each router validates a command, applies the refusal policy, and keeps rows in memory.
