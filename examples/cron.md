# Running on a schedule

```
*/30 * * * * cd /opt/release-notify && .venv/bin/python release_notify.py >> logs/run.log 2>&1
```
