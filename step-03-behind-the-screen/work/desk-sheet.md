# Copperleaf Receivables Desk: Desk Sheet

**For:** Rosa, Finance Manager
**Step 03: Behind the Screen** (draft for Rosa to read; nothing here has been sent to anyone)

This page says where the AI's receivables work runs, what it can reach, what it must never do, and who signs. It describes the setup as it looked in the working chat. Anything marked **To confirm** is something I could not see and the learner must check in their own project settings.

---

## 1. Where the work runs

- **This project, on my computer.** The AI works in a Claude project on my own computer. It reads Copperleaf's files from one folder on my disk and writes its drafts into this step's `work/` folder. Files saved there stay on my computer until I review, commit and push them myself in GitHub Desktop.
- **A scheduled job, on my computer.** A scheduled task in Claude Desktop runs on my computer at the set time, so the computer must be awake and Claude Desktop open. Each run starts fresh and knows only its instruction and what was saved to files.
- **A borrowed cloud desk.** Some work (for example a cloud session, or code the AI runs in the app's own workspace) runs on a temporary desk in the cloud instead. It is cleared when the job ends, so anything worth keeping must be saved to my folder, not left on that desk.

## 2. What it can reach

As seen in the working chat:

- **Folder:** `/Users/sarosh/Desktop/one`, with the project in `/Users/sarosh/Desktop/one/learn-ai-at-work`. The file tool can read and write anywhere under `one`, which is wider than the bootcamp folder alone.
- **Connected apps (connectors):** Google Drive, Gmail, Supabase and Claude Docs. Gmail can send, reply and forward; Google Drive can share and trash files. The receivables work needs none of these.
- **Not seen:** a GitHub connector. Other services (Figma, FreshBooks, Vercel and similar) are not usable in this chat.
- **The web:** yes, it can search the web and open pages.
- **Its own workspace:** a temporary cloud workspace (the borrowed desk above) that is cleared when the job ends.

**To confirm:** this is what the chat can use. I could not see the project's own settings. After Step 03 instruction 3, the project should keep only the bootcamp folder and the GitHub fork, with Gmail, Google Drive and Supabase removed.

## 3. What it may never do

From the instructions given for this project:

- Never send, email, message, pay or delete anything, and never contact a customer.
- Draft only. Drafts go in the step's `work/` folder.
- If a task seems to need any of those actions, stop and ask me.
- Never commit or push. I review, commit and push in GitHub Desktop.
- Never change any `README.md` file or anything in the `copperleaf/` folder.

Also from the repository's rules: no real personal or company data goes into the apps or the repo, and no email or message is ever really sent.

**To confirm:** the "never send, email, message, pay or delete" line has to be added to the project's instructions in the settings (Step 03, instruction 4). This is an instruction, not a lock. It is only a permission once the Gmail connector is removed.

## 4. Who signs

Nothing the AI prepares goes to a customer without a person's yes.

- **A person sends every customer message.** No tool may send a reminder automatically (policy section 5.3).
- **The person using the AI checks its work and stays responsible for it** (section 10.4).
- **Section 11 sets who approves what.** The Credit Controller (Ben) drafts and proposes. The Finance Manager (Rosa) approves and signs: she signs and sends the final notice at 45 days, and approves placing an account on hold. Rosa signs before anything goes to a customer from this desk.

Source: `copperleaf/policies/credit-and-collections-policy.md`, version 4.0, sections 5.3, 10.4 and 11.
