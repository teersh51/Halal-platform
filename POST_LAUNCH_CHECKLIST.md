# Post-Launch Checklist 📋

**Perform these checks immediately after public release.**

## Day 0: Launch Day
- [ ] **Sanity Check:** Log in and view dashboard on production URL.
- [ ] **Monitoring:** Verify Cloud Logging is receiving data.
- [ ] **Health:** Confirm `/health` returns `{"status": "ok", ...}`.
- [ ] **Registration:** Create a new "Test User" account (do not confirm email if using fake data).
- [ ] **Security:** Verify `DEBUG=False` (no stack traces in 500 errors).

## Day 1: 24 Hours Post-Launch
- [ ] **Error Rate:** Check if error rate is < 0.1%.
- [ ] **Latency:** Check if p95 latency is < 500ms.
- [ ] **Database:** Check connection count and CPU usage.
- [ ] **User Feedback:** Review initial support tickets.
- [ ] **Backups:** Verify the first automated daily backup succeeded.

## Week 1: Stability
- [ ] **Performance:** Review Cloud Run auto-scaling behavior.
- [ ] **Financials:** Verify investment records match database entries.
- [ ] **Logs:** Check for warnings/deprecation notices.
