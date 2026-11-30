---
name: meeting-link
description: "Extract the join URL, meeting ID, and passcode from a Zoom, Teams, or Google Meet invitation, prune dial-in and SIP boilerplate, and draft and stage the scheduling confirmation email. Use when a meeting time is settled (after when2meet or calendar-schedule) and the confirmation email needs its online link, or when the user pastes a noisy invite to clean up. Never sends mail or writes to the calendar."
---

# Meeting Link Confirmation

Turn a settled meeting into a staged confirmation email that carries the online join details inline. Cross-institution `.ics` invites often land in junk or fail to sync between Exchange and Google Workspace tenants, and promising the link later forces a second email, so the link goes in the confirmation itself. The scripts named below are worked examples; write your own equivalents.

## Workflow

1. **Locate the invitation.** The researcher creates the meeting themselves (Zoom client, Outlook, calendar app). Find its text in one of three ways:
   - The calendar event, read-only (this example uses icalBuddy on macOS):

     ```bash
     python3 operations/scripts/format_meeting_link.py \
       --event "<title or unique substring>" --date YYYY-MM-DD
     ```

     An exact title match wins; an ambiguous substring fails and lists the candidates.
   - Pasted or clipboard text: `pbpaste | python3 operations/scripts/format_meeting_link.py --stdin`.
   - A standing personal room or bare link: `--text "<url and passcode line>"`. Personal-room URLs and passcodes stay in the draft for that meeting, never in the skill.
2. **Extract.** The script prints the clean block (default `--format text`), or `--format json` for `{platform, join_url, meeting_id, passcode}`. It keeps the URL with the embedded token (Zoom `pwd=`, Teams `/meet/…?p=`), unwraps Outlook Safe Links, and drops one-tap mobile, regional dial-in, SIP/H.323, invitation-list, and help/options links. When an invite carries two platforms (a Teams add-in on a Zoom invite), it fails until you pass `--platform`. A non-zero exit means no join URL was found; ask the researcher rather than guessing one.
3. **Draft.** Write the email to your project's outgoing-drafts folder, for example `inbox/messages/YYYY-MM-DD Recipient - Subject.md`, under your email style rule: the date, time with time zone, and purpose in one or two sentences, then the block from step 2 pasted verbatim as its own paragraph, then a short sign-off. Use the default text format: the stager renders consecutive lines with line breaks and the mail client links the bare URL. Keep a past confirmation as an exemplar if you have one.
4. **Link the send-task.** Add the open send-task, with a link to the draft, to the project's task list, or to a standalone task list when the meeting has no project.
5. **Stage.** Preview, then open the compose window for the researcher to review and send:

   ```bash
   python3 operations/scripts/stage_email_drafts.py --file "<draft path>" --dry-run
   python3 operations/scripts/stage_email_drafts.py --file "<draft path>"
   ```

## Boundaries

- Draft and stage only; the researcher sends. Never send through mail tools.
- Read-only toward the calendar. Creating or changing the event is `calendar-schedule` work and needs its event-level authority.
- Real join URLs and passcodes belong only in the draft for that meeting. Exemplars, tests, handoffs, and reports use placeholders.

## Resources

- Your invite-cleaning script, e.g. `operations/scripts/format_meeting_link.py`, with its own test.
- Your draft-staging script, e.g. `operations/scripts/stage_email_drafts.py`, for step 5.
- `when2meet` and `calendar-schedule` settle the time before this skill runs.

## Verification

- The extracted URL, meeting ID, and passcode match the event notes, and the draft contains no dial-in, SIP, or one-tap lines.
- The send-task exists with its link to the draft, and the `--dry-run` preview shows the intended recipients.
