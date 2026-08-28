# systemd-why

One command: is the unit active, last exit, and the last log lines. For the service that just died at 3am.

```bash
python why.py nginx
python why.py wings --lines 80
```

Uses `systemctl` + `journalctl`. Python 3.8+.
