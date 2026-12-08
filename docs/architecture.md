# dispatch-lane layout

The reply path is still classifier, policy, responder, worker. Tickets are the record around that path.

```
message
  -> classifier / deskbook.rank_intents
  -> policy limits
  -> macro fill (invoice, amount, email)
  -> ticket row in var/tickets.sqlite
  -> status machine
  -> SLA clock
  -> audit rows, append only
```

Status only moves along the table in `lane.tickets.TRANSITIONS`. Outage jobs in the older sqlite are the paging note. They are not the ticket.

| process | port |
| --- | --- |
| gateway | 8200 |
| classifier | 8201 |
| policy | 8202 |
| responder | 8203 |
| worker | no port |
| tickets | 8205 |

SLA hours: outage 1, access 4, billing 48, anything else 72. `due` starts at 75% of that. `breached` is past it. Closed tickets drop off the clock.
