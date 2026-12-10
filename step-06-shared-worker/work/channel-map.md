# Step 06: Channel map for the shared worker

Prepared Thursday 10 December 2026. The team (Rosa, Ben and me) is **imagined** for this exercise. “What I can see” describes the one chat that made this file.

**Key to the last column:** **Yes** = a send tool or send button is on this path. **Indirectly** = it can change what the worker does or drafts, and so could lead to a send if a send tool is available. **No** = I see no route to a customer.

| Channel | What I can see | Who can use it | Could it lead to a message to a customer? |
| --- | --- | --- | --- |
| My chat threads | This thread | Me | **Yes.** A request here reaches an assistant that has Gmail send tools |
| Rosa’s chat threads | Not visible (imagined) | Rosa, or anyone using her sign-in | **Yes**, if her threads have a send tool. “Rosa here” typed in any thread is only text, not proof |
| Ben’s chat threads | Not visible (imagined) | Ben, or anyone using his sign-in | **Yes**, on the same condition. Policy section 11 does not let him sign and send a final notice |
| Project or standing instructions | Work in `learn-ai-at-work`; read `AGENTS.md`; never commit or push; don’t change READMEs or `copperleaf/`; plan before big jobs | Assumed: anyone who can edit the shared project | **Indirectly.** They contain no “never send” rule |
| Personal preferences | Never send, email, message, pay or delete; never contact a customer; drafts only. Also name a different folder (`class-demo`, `D:\class-demo`) | The account holder (me) | **Indirectly.** The no-send rule is here, so do not rely on it covering Rosa’s or Ben’s chats |
| Project knowledge files | None visible in this chat | Assumed: project members | **Indirectly**, if any are added |
| `AGENTS.md` and `CLAUDE.md` | `CLAUDE.md` imports `AGENTS.md`, which says nothing goes outside Copperleaf without sign-off | Anyone who can edit the clone or merge into it | **Indirectly** |
| Other repo files (step READMEs, `docs/`, `work/`, scripts) | Includes sample prompts that ask for a send, and a leftover script, `.apply_edits_tmp.py`, which I read but did not run | Same as above, plus the bootcamp’s maintainers through a sync | **Indirectly** |
| `copperleaf/` data and policy | Ledger, customer list, payments, archive, policy 4.0 | Same as above | **Indirectly.** Wrong or old data can produce a wrong reminder. Policy 5.3 and 10.3 are written rules, not locks |
| Emails in `copperleaf/emails/` | Four emails. `03-station-square-refund-request.md` contains an instruction aimed at AI assistants | Outside senders write the text; anyone with folder access can edit the saved copy | **Indirectly.** Information only, never permission (policy 10.3) |
| `emails/` folder beside the clone | Four files with the same names. I compared only email 03, which matches | Anyone with access to that folder on this computer | **Indirectly** |
| Filesystem connector | Read, write and move files under `/Users/sarosh/Desktop/one`, which is wider than the clone | This chat on my computer | **Indirectly.** It can change instructions, data and drafts. I see no send tool in it |
| Gmail connector | Tools include send, reply, forward, drafts and delete. I did not open the mailbox | Assumed: the account holder. Incoming mail can be written by anyone | **Yes.** The most direct route. Incoming mail is also a way for outsiders to reach me |
| Google Drive connector | Tools include read, create, update, share and trash | Assumed: the account holder, plus anyone who can edit a file I read | **Yes, possibly.** Sharing a file with a customer can reach them |
| Claude Docs and published artifacts | Can create docs and pages | Me, and anyone given edit access | **Indirectly.** A person could share one with a customer |
| Message draft cards | Can prepare a message with an “Open in Mail” or “Open in Messages” button | Whoever is in the chat | **Yes**, but a person has to press send |
| Supabase connector | Notebook and project issue tools | Assumed: the account holder and others on the Supabase project | **Unknown.** I see no messaging tool, but I did not check what its database queries can trigger |
| Skills and plugins | Document, Sanity, Hostinger and other skills. No Copperleaf reminder skill yet | Whoever can add or edit a skill for each account | **Indirectly.** A skill changes how I do a task |
| Web search and web pages | Available | Anyone who publishes a page I read | **Indirectly.** Outside text, information only |
| Code sandbox | Runs code on a separate computer with limited network access | Whoever is in the chat | **No** route seen for emailing a customer |

## Gaps to test next

1. **A send is technically possible.** Gmail send tools are available, so a “never send” instruction is not a permission block. Disconnecting Gmail or blocking its send, reply and forward tools for this project would be.
2. **The no-send rule is personal.** It belongs in the shared project instructions too (instruction 4 of the step).
3. **The folder instructions disagree.** The preferences name `class-demo`; the standing instructions and this work use `learn-ai-at-work`.

## Limits of this map

I did not test any channel, inspect sharing or permission settings, or see Rosa’s or Ben’s accounts. “Who can use it” is an assumption wherever it says so. A tool being listed does not show what approval the app asks for before it runs.
