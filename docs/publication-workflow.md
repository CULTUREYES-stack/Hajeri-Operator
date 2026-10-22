# Daily journal and scheduling

Status: private repository; automatic publication disabled. The GitHub repository variable `JOURNAL_ENABLED` must equal `true` before the publishing job can run, including manual dispatch.

## Daily handoff

1. Mohamed supplies the day's facts, outputs and intended public message in the conversation.
2. Prepare `drafts/YYYY-MM-DD.md` using the template. Check claims against the supplied evidence, identify provisional numbers, and exclude private methodology.
3. When the entry is ready for the journal, place it in `queue/YYYY-MM-DD.md` and replace the draft marker with `<!-- ready-for-journal -->`. This is a deliberate editorial step, not something the cron infers from logs.
4. The workflow validates due entries, moves them to `updates/`, rebuilds the journal index and commits only those paths. Existing dated entries are never overwritten automatically.

The initial daily entry is a draft and is not queued. No new entry means no publication and no invented update. The workflow cannot read chat messages, generate research claims or post to social accounts.

## Schedule prepared, not enabled

The workflow contains a placeholder daily cron at **16:00 UTC / 20:00 Asia/Dubai**. Mohamed has not chosen a publication time yet. Leave `JOURNAL_ENABLED=false` until the time and start date are agreed. GitHub scheduled runs can be delayed; this is not an exact-time delivery service.

After scheduling is agreed, update the cron if needed, enable the variable and use the Actions page to run manually or wait for the schedule. Date eligibility uses Asia/Dubai. The same workflow works while the repo is private; it does not change repository visibility, create releases or upload weights.

Local validation without publishing:

```sh
python3 -B -m unittest discover -s tests -v
python3 -B scripts/publish_updates.py
```

The script defaults to dry run. `--apply` changes journal files locally; it does not push. Keep credentials in GitHub's built-in token mechanism, never in entries or workflow files.

Reference: [GitHub scheduled workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule), [workflow token permissions](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token).

## Public launch later

Making this repository public exposes **its Git history**, including drafts. Therefore even private preparation excludes training methods and secrets. Review all tracked history and final inference artifacts before an explicit public-launch decision. The scheduler cannot make that decision.
