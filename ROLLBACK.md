# Rollback Protocol 🚨

**Use this guide in case of critical production failure.**

## Triggers for Rollback
*   API Error rate > 5% for 5 minutes.
*   Data corruption detected.
*   Critical security vulnerability found.
*   Core user flow (Investment) broken.

## Strategy A: Application Version Rollback (Cloud Run)
**Time to recover:** < 2 minutes

1.  **Identify Last Known Good Revision:**
    *   Go to Google Cloud Console > Cloud Run > `halal-backend`.
    *   Click "Revisions" tab.
    *   Find the previous green revision (e.g., `halal-backend-00005-xyz`).

2.  **Route Traffic:**
    *   Select the good revision.
    *   Click "Manage Traffic".
    *   Set traffic to **100%**.

3.  **Verify:**
    *   Check `/health` endpoint.
    *   Check logs for error reduction.

## Strategy B: Database Point-in-Time Recovery
**Time to recover:** 15-30 minutes

**WARNING:** This will revert all data changes since the backup. Use only for data corruption.

1.  **Select Instance:**
    *   Console > SQL > `halal-db-instance`.

2.  **Restore:**
    *   Click "Backups".
    *   Choose the latest automatic backup *before* the corruption event.
    *   Click "Restore".

3.  **API Downtime:**
    *   The API will throw 500 errors during restore.
    *   Consider enabling "Maintenance Mode" page on the Web App.

## Emergency Contacts
*   **DevOps Lead:** [Phone/Email]
*   **CTO:** [Phone/Email]
