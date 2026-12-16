# Excellent Books for Codex

Ask questions about your own Excellent Books data in plain language. The connector finds the right
report or register, runs it in your Excellent Books and passes the answer to the AI. It signs in as
your own Excellent Books user, so it sees only what your user may see. INSTALL.md, one folder up,
has the install steps.

How Excellent Books works: add the free Excellent Knowledge connector, https://knowledge.excellent.ee/mcp

## What leaves your computer

### How the data moves

- Apart from product help questions, the connection sends data from your Books only to OpenAI's Codex / ChatGPT and to your own Books server. If Excellent hosts your Books server, Excellent runs that server.
- The connection gets its report catalogue and a small control file from Excellent. These requests contain no data from your Books. Excellent's server sees the network address.
- If you ask for product help, your AI writes a question and sends it to Excellent's help server. The question can contain data from your Books. The server does not store it.
- If you also add the Excellent Knowledge connection, your AI can send search text to Excellent. This text can contain data from your Books. The server keeps the last 1,000 searches in memory, with the time and the network address. A restart deletes them.
- Books has a report that reads the log of your Books server. A user whose Books account can run this report can read the log through this connection. The log shows the names, e-mail addresses and IP addresses of other users.

### What the connection records

- The connection keeps two logs on this computer. The usage log holds the tool, the time, the duration, the result, the versions and the type of AI app. The change log holds the time, the register, the action, the result and, for some changes, the document number.
- The connection does not send these logs to Excellent.

If a question must stay private, keep it out of product help and the Excellent Knowledge connector.

On its first start the plugin downloads the uv program from GitHub (Astral's official release,
checked against a fixed SHA-256) and a Python runtime through it, into
`%LOCALAPPDATA%\ExcellentBooksMCP-Plugin`. Your Books login is saved in the same folder.

## Writing

Writing is a setting, off as installed. Approving a change in Excellent Books does what approving
it there does: an invoice is posted to the ledger, a delivery moves stock. Codex can run commands
on this computer, and an AI that can run commands or control your browser acts as you and could
approve too; the connector cannot tell its click from yours.

**The AI can be wrong.** Ask it which report or register an answer came from, and check important
figures in Excellent Books before you act on them.

**info@excellent.ee**

## Third-party licences

Barlow Semi Condensed is distributed under the [SIL Open Font License 1.1](ebmcp/OFL-Barlow.txt).
