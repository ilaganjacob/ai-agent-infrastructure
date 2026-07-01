# Service Status

```
● hermes-gateway.service - Hermes Agent Gateway - Messaging Platform Integration
     Loaded: loaded (/etc/systemd/system/hermes-gateway.service; enabled; preset: enabled)
     Active: active (running) since Wed 2026-07-01 22:24:09 UTC
   Main PID: 14216 (hermes)
      Tasks: 7
     Memory: 122.3M
        CPU: 3.711s
     CGroup: /system.slice/hermes-gateway.service
             └─14216 /usr/local/lib/hermes-agent/venv/bin/python -m hermes_cli.main gateway run
```

# Gateway Logs

```
2026-07-01 22:24:12,764 WARNING [Telegram] Connecting to Telegram (attempt 1/8)…
2026-07-01 22:24:13,197 INFO [Telegram] Connected to Telegram (polling mode)
2026-07-01 22:24:13,428 INFO ✓ telegram connected
2026-07-01 22:24:13,831 INFO [Telegram] set_my_commands OK (60 commands)
2026-07-01 22:24:13,441 INFO Gateway running with 1 platform(s)
2026-07-01 22:24:14,495 INFO Gateway housekeeping started (interval=60s)
```

# Bot Info

```
Bot username: @codepker_bot
Status: Online and accepting messages
Connection: Long polling (no webhook)
Last restart: Clean (no crash)
```
