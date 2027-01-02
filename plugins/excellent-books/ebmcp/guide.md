# Excellent Books MCP: guide for users

Ask questions about your own Excellent Books data in plain language. There are four ways to connect, all from https://booksmcp.excellent.ee/start:

- **Claude on the web and on your phone**: nothing to install. You sign in with MyStandard. This is the easiest way.
- **ChatGPT on the web, desktop and phone**: nothing to install. Open Excellent Books in the ChatGPT directory. Press **Connect** and sign in with MyStandard.
- **Microsoft Copilot (Copilot Studio)**: nothing to install. Someone in your company adds Excellent Books to a Copilot Studio agent once, and each colleague signs in with MyStandard.
- **Claude Desktop** (Windows, macOS): an extension you install in Claude Desktop.

Whichever way you connect, the connector signs in to Excellent Books as your own Excellent Books user and passes the answers to your AI.

## claude.ai and your phone: nothing to install

### Before you sign in: which browser

The approval page works in the browser where you connected until the service restarts. After a restart, such as a deploy, reconnect the connector to use the approval page again. If you switched on chat approval, it keeps working across restarts.

Before you sign in:

- Use a browser profile of your own, or a private window that you close when you leave.
- On a shared computer, use a private window only. To end the approval access at once, close every private window of that session (they share its cookies, so one window left open keeps the access), or delete this browser's cookies for booksmcp.excellent.ee.
- Anyone using the same browser profile while the access lasts can approve your changes.

### Signing in

1. Open [Excellent Books in the Claude directory](https://claude.ai/plugins/id/plugin_01UMBMszCMV1WeBRVoaWiHXV) and add it once. It then works everywhere you use Claude with the same account: claude.ai, the Claude Desktop app, the Claude phone apps and Claude Code. On a Claude Team or Enterprise plan, the organization owner adds Excellent Books once; members then connect. If the directory does not work for you, add `https://booksmcp.excellent.ee/mcp` by hand at [claude.ai](https://claude.ai) under **Plugins → Add → Add custom connector**. On a Team or Enterprise plan, the owner does it under **Organization settings → Connectors → Add connector → Add a custom connector**.
2. On the **Excellent Books sign-in** page, enter your Books server address and the codes of the companies you want to use. Sign in with MyStandard. Your Books user's login e-mail address must match the one in MyStandard. You can connect to the companies on that server that your Books user can access. The connector connects only to Excellent Books servers that Excellent has enabled for it; if your address is refused, ask your Excellent consultant. If your Books server accepts REST API calls only from listed IP addresses (setting “Access to Functions from Web”), add booksmcp.excellent.ee's address 80.79.120.239 to that list.
3. Tick the personal data box (required). The writing tick appears only where Excellent has switched hosted writing on: your tick decides whether your connection can write. One switch covers every kind of write. A supplier payment is saved only as a draft: the AI cannot order it or send it to the bank.
4. To read the personal data text again, or to change the writing or chat approval choice, first tell your AI: “Sign me out of Excellent Books.” Then disconnect the connector in your AI client and connect it again: the sign-in page asks again. A new sign-in makes a new connection, and the old one keeps its choices until it is signed out. If you already removed the connector, withdraw the access in MyStandard.

The AI sees eight tools with hosted writing switched off and thirteen with it switched on. Without your own writing tick, your connection cannot use the write tools. Some reports do not run on this connection, on some Books versions none do: the AI then says so and can try to answer from your registers instead.

Use the Claude Desktop extension on your computer and the hosted connector on your phone. If both are available in Claude Desktop, switch off the one you are not using in that chat.

### What leaves your computer

#### Sign-in and sign-out

- You sign in with MyStandard. Excellent never sees your Books password.
- Excellent keeps your sign-in token encrypted, so that you stay signed in.
- To sign out, write to your AI: “Sign me out of Excellent Books.”
- If you only remove the connection from your AI app, you stay signed in.
- If you do not use the connection for 30 days, it signs you out.

#### How the data moves

- Requests and answers go through Excellent's servers in Estonia (EU).
- If you ask for product help, your AI writes a question and sends it to Excellent's help server. The question can contain data from your Books. The server does not store it.
- If you also add the Excellent Knowledge connection, your AI can send search text to Excellent. This text can contain data from your Books. The server keeps the last 1,000 searches in memory, with the time and the network address. A restart deletes them.

#### What Excellent records

- For each request: the time, the tool, the result, the duration, the version, the type of AI app, your Books server and company code, a connection label, the report, register or help page, the names of the fields used to search, filter, sort, group or add up, the number of values given, the number and duration of reads from Books, and the number of records, rows and kilobytes in the answer.
- For each approved change: the time, a connection label, the register, the action, an approval reference, the waiting time, how you signed in, the result, the duration, the number of records and lines, whether stock moved, and the document number.
- For each sign-in: the time, a connection label, your choices, and the name and return address of the AI app.
- For each web request: the time, the network address, the page and usually the browser or app name.
- Apart from the document number, the request and change records contain no field values, previews or questions. Excellent deletes them after about 90 days, or earlier.
- Excellent keeps daily totals for each company longer, to calculate the price of the service.

What Excellent's server records about your use (usage lines, sign-in records, the write audit trail) is listed in the personal data text on the sign-in page and in the [privacy policy](https://booksmcp.excellent.ee/privacy/en.html); the [terms of use](https://booksmcp.excellent.ee/terms/en.html) are separate. To sign out, see also the [sign-out help page](https://booksmcp.excellent.ee/signout).

### Approving a change

Chat approval is off by default, so you approve changes on the approval page unless you switch it on at sign-in and say yes in the chat.

When you use the approval page:

1. The AI prepares a change and shows you a preview with a link to that change's approval page. Nothing is written.
2. Open the approval page. **Check the address first: it must start with `https://booksmcp.excellent.ee/approve`.**
3. The page shows the stored preview: where it goes (server, company, your Books user), which AI app asked, and every field that will be set or changed. A change that posts to the ledger, moves stock or changes a payment asks you to tick that you understand before Approve goes through.
4. Press **Approve** or **Decline**. Then go back to the chat. The click alone does not send the write: the AI carries out the approved change and reads it back. If the AI has stopped waiting, ask it to continue.

Once this browser has approval access, bookmark `https://booksmcp.excellent.ee/approve`: it lists every change waiting for your approval in this browser, so you can use the bookmark instead of the link. **Decline all** there declines the changes still waiting in this browser; changes already approved are not affected. To give a different browser approval access, disconnect the hosted connector in your AI client and sign in with MyStandard again using that browser.

With browser approval, nothing is saved until Approve is pressed in the approval window. Anyone using the browser profile that holds the approval window can press it, so approve only in a profile of your own. A chat-only AI client, with no tool that controls your browser, your screen or a command line on this computer, cannot press it. An AI with such a tool (a browser extension, computer use, or a command line as in Claude Code) acts as you and could press Approve too; the connector cannot tell its click from yours.

If you switch on approval in the chat, a change is saved after you say yes in the chat. A change that posts to the ledger, moves stock or changes a payment says so before you answer. Your AI passes that yes on, and the connector cannot check that it came from you. Include the approval code from the preview when you say yes. Some changes, such as very long ones, cannot be approved in the chat; the AI then says so.

Limits:

- A preview can be approved for up to 15 minutes after the AI made it. After you approve, the AI must start carrying the change out within five minutes of your click and before those 15 minutes end; otherwise the approval lapses and nothing is written. Once saving has started, these limits no longer stop it. If the service stops meanwhile (an update or a restart), the record being sent gets time to finish, the rest of a batch is not attempted, and the AI is told which ones where it can be; if the outcome is missing or unclear, check in Excellent Books before you ask again.
- The AI waits for at most three changes of one connection at a time. The approval page lists every change waiting for you, which can be more than three. One click approves one change; there is no "approve all".
- The approval page needs the browser you used to sign in. The AI client's access to the connector does not give it access to that page.
- If you are not sure a change was saved, check in Excellent Books before you ask again.

### It stopped working after some weeks

After 30 days without use, the connection signs you out.

1. In your AI app, open **Plugins** (**Connectors** in older layouts).
2. Disconnect Excellent Books.
3. Connect it again.
4. Sign in with MyStandard.

## ChatGPT on the web, desktop and phone: nothing to install

Works on the web, on your phone and in the desktop app on both Windows and Mac.

### Add Excellent Books from the ChatGPT directory

1. Open [Excellent Books in the ChatGPT directory](https://chatgpt.com/plugins/plugin_asdk_app_6b0dc5b85ed88191a04d370e7103e8df) and press **Connect**.
2. On the Excellent Books sign-in page enter your Books server address and the codes of the companies you want to use, then sign in with MyStandard.
3. Start a new chat and ask a question about Books.

In ChatGPT Business and Enterprise, your ChatGPT admin decides which plugins are available. If you cannot add Excellent Books, send your admin the link above. Each person signs in with their own Books details and sees only what their own Books user may see.

Did you add Excellent Books by hand earlier? It keeps working, and you do not need to change anything.

### By hand: ChatGPT Business or Enterprise

Use these steps only if the directory does not work for you. Your ChatGPT admin adds Excellent Books once for the whole workspace:

1. At admin.openai.com open **Plugins**, press **Add** and choose **Create MCP plugin**.
2. Name: `Excellent Books`. Server URL: `https://booksmcp.excellent.ee/mcp`. Authentication: OAuth.
3. Tick “I understand and want to continue” and press **Create**.
4. The **Excellent Books sign-in** page opens. The admin signs in with their own Books details; this connects only them.
5. Set **Availability** to **Available**.

Then everyone turns on Excellent Books under **Plugins** in ChatGPT and signs in with their own Books details the first time. Each person sees only what their own Books user may see.

### By hand: your own ChatGPT (Plus or Pro)

1. Open **Plugins**, the **MCPs** tab, press **Add** and choose **Add MCP server**.
2. Name: `Excellent Books`. Type: **Streamable HTTP**. URL: `https://booksmcp.excellent.ee/mcp`. Press **Save**.
3. Press **Authenticate** next to **excellent_books**. On the **Excellent Books sign-in** page enter your Books server address and the codes of the companies you want to use, then sign in with MyStandard.

In the desktop app it works in **Work** mode.

Signing in, what leaves your computer and approving a change work as described in the first section of this guide. Nothing changes in Books without your approval. To sign out, tell ChatGPT: “Sign me out of Excellent Books.”

### The plugin on your own computer (Codex app on Windows, special cases)

1. Download the package (zip) from https://booksmcp.excellent.ee/start.
2. Right-click the downloaded file, choose **Extract All…** and extract it into a folder you keep, for example `Documents\Excellent Books for Codex`.
3. Open Codex: **Settings › Plugins › Add** and choose that folder. Press **+** next to **Excellent Books**.
4. Start a new chat and ask a question about Books. The first start takes a minute or two. A **Connect Excellent Books** page opens in your browser: fill in the details, tick the personal-data box and press **Test connection and save**.
5. When the page says **Connected**, go back to Codex and type `continue`.

The plugin runs on your own computer. In Codex, ask for the Excellent Books guide: the plugin has its own, with what leaves your computer and how writing works there.

#### How the data moves

- Apart from product help questions, the connection sends data from your Books only to OpenAI's Codex / ChatGPT and to your own Books server. If Excellent hosts your Books server, Excellent runs that server.
- The connection gets its report catalogue and a small control file from Excellent. These requests contain no data from your Books. Excellent's server sees the network address.
- If you ask for product help, your AI writes a question and sends it to Excellent's help server. The question can contain data from your Books. The server does not store it.
- If you also add the Excellent Knowledge connection, your AI can send search text to Excellent. This text can contain data from your Books. The server keeps the last 1,000 searches in memory, with the time and the network address. A restart deletes them.
- Books has a report that reads the log of your Books server. A user whose Books account can run this report can read the log through this connection. The log shows the names, e-mail addresses and IP addresses of other users.

#### What the connection records

- The connection keeps two logs on this computer. The usage log holds the tool, the time, the duration, the result, the versions and the type of AI app. The change log holds the time, the register, the action, the result and, for some changes, the document number.
- The connection does not send these logs to Excellent.

## Microsoft Copilot (Copilot Studio): nothing to install

Someone in your company who builds agents in Microsoft Copilot Studio adds Excellent Books to an agent once. The steps are on https://booksmcp.excellent.ee/start/en.html#copilot. Colleagues then use that agent, and each of them signs in to Excellent Books with MyStandard the first time.

Keep the tool's **Authentication** at **End user**. Then each person reads Books with their own Books user. If the tool uses the maker's sign-in instead, every colleague reads Books with the maker's rights.

Signing in and approving a change work as described in the first section of this guide. Nothing changes in Books without your approval.

## Claude Desktop (Windows, macOS)

The extension runs on your own computer, signs in to Excellent Books as your own Excellent Books user, and passes the answers to Claude.

### Get started in Claude Desktop

1. Download the extension from https://booksmcp.excellent.ee/start and drag the file into **Settings → Desktop app → Extensions** in Claude Desktop. Press **Install**.
2. Start a new chat and ask a question about Books. The **Connect Excellent Books** page opens in your browser.
3. Enter the server address, each company code on its own row, and your Books user and password. Read the personal data text and tick the box if you agree. Press **Test connection and save**.
4. When the page says **Connected**, go back to Claude and type `continue`.

### Whose rights apply in Claude Desktop

The connector works as the Excellent Books user saved on the Connect Excellent Books page. It sees and changes only what that user may see and change, and Excellent Books checks those rights on every call.

- Each person uses their own Excellent Books user. Do not share one login between people.
- What your user cannot open in Excellent Books, the connector cannot open either.
- To check the server address, companies and user, ask Claude to open the Excellent Books settings. The approval window also names the server, company and Books user a change goes to.

### What leaves your computer

#### How the data moves

- Apart from product help questions, the connection sends data from your Books only to Claude and to your own Books server. If Excellent hosts your Books server, Excellent runs that server.
- The connection gets its report catalogue and a small control file from Excellent. These requests contain no data from your Books. Excellent's server sees the network address.
- If you ask for product help, your AI writes a question and sends it to Excellent's help server. The question can contain data from your Books. The server does not store it.
- If you also add the Excellent Knowledge connection, your AI can send search text to Excellent. This text can contain data from your Books. The server keeps the last 1,000 searches in memory, with the time and the network address. A restart deletes them.
- Books has a report that reads the log of your Books server. A user whose Books account can run this report can read the log through this connection. The log shows the names, e-mail addresses and IP addresses of other users.

#### What the connection records

- The connection keeps two logs on this computer. The usage log holds the tool, the time, the duration, the result, the versions and the type of AI app. The change log holds the time, the register, the action, the result and, for some changes, the document number.
- The connection does not send these logs to Excellent.

If a question must stay private, keep it out of product help and the Excellent Knowledge connector. A file you attach to the chat, such as a supplier's delivery note, goes to Claude whether writing is on or off.

### Writing to Excellent Books from Claude Desktop

Ask Claude to open the Excellent Books settings. On the **Connect Excellent Books** page, open **More settings**, select **Allow saving changes**, and press **Save these choices**. Quit Claude Desktop and open it again to turn writing on. Switching it off takes effect as soon as you save the choice. When writing is off, the connector only reads. One exception: when it downloads a sales invoice as a PDF, Books marks the invoice as printed.

When writing is on:

- The AI can prepare new records and changes in the supported registers and fields, within your Excellent Books rights: quotations, orders, sales invoices, deliveries, purchase orders, purchase invoices, payments, contacts, items and more. One switch covers every kind of write. A supplier payment is saved only as a draft: the AI cannot order it or send it to the bank.
- By default, the connector opens an approval window in your browser on this computer. The window shows what will be saved. Decline throws that preview away. Anything approved before it, such as a new supplier or item made for a delivery, stays in Excellent Books.
- With browser approval, nothing is saved until Approve is pressed in the approval window. Anyone using the browser profile that holds the approval window can press it, so approve only in a profile of your own. A chat-only AI client, with no tool that controls your browser, your screen or a command line on this computer, cannot press it.
- If you switch on approval in the chat, a change is saved after you say yes in the chat. A change that posts to the ledger, moves stock or changes a payment says so before you answer. Your AI passes that yes on, and the connector cannot check that it came from you. Include the approval code from the preview when you say yes. To turn on this option, select **Approve in chat** under **More settings** on the Connect Excellent Books page. Press **Save these choices**, then quit Claude Desktop and open it again. Switching it off takes effect as soon as you save the choice. Long previews and changes that need a check for an unfinished write still open the approval window.
- An AI with such a tool (a browser extension, computer use, or a command line as in Claude Code) acts as you and could press Approve too; the connector cannot tell its click from yours. Do not let such an AI work with Excellent Books while writing is on.
- Claude Code can run commands on this computer, so with Claude Code, leave writing off.
- A preview stays open for 15 minutes. If you have not pressed Approve after about two minutes, the AI is told the window is still waiting. Once you have pressed it, ask the AI to continue. If saving has not started within five minutes of your approval, and within those 15 minutes, the approval lapses and nothing is saved. A save that has started is finished.
- If you are not sure a change was saved, check in Excellent Books before you ask again. If the connection dropped during the write, check the result first. Then restart Claude Desktop.
- Keep Claude Desktop's own confirmation for the connector's write tool switched on. It is a second check, not the one the connector relies on.

### Personal data in Claude Desktop

The connector reads Excellent Books only after you accept the current personal data text on the Connect Excellent Books page. If the wording changes, the page asks you to decide again. To withdraw consent, ask Claude to open the Excellent Books settings. On the page, tick **Yes, remove the saved login** and press **Remove saved login**. This removes the login from this computer and withdraws consent for this connection. Answers already sent stay with Claude under your agreements with Anthropic.

To change the saved login, ask Claude to open the Excellent Books settings and enter the details on the Connect Excellent Books page.

## What you can ask

The page https://booksmcp.excellent.ee/questions has example questions by topic, in seven languages. You can also ask your AI: “What can I ask you about our Books?”

Examples:

- How much do our customers owe us right now?
- Which purchase invoices are unpaid?
- Which expense claims are unpaid?
- Which customers still have unused prepayments?
- Do we have unused supplier prepayments? Show the balance by supplier in base currency.
- Which quotations were accepted this quarter?
- List projects with customers and start dates.
- Show the monthly results of department KONTOR from September to November.
- Show transaction PAYMT.86. Its Estonian number is TAS.86.
- What do we pay each supplier for item 2006? Show its prices in every price list.
- Which counted quantities differed from the stock quantities saved on the last stocktaking?
- What did customers return this quarter? Show quantities by item and customer.
- Show me the trial balance for last month.
- What was posted to account 5110 in November?
- Find postings with “rent” in the posting text or the transaction comment. Show the full posting text and where you found the word.
- How did department KONTOR do in November? Show income and expenses. Compare the result with November last year.
- Which object types do we have? Show the number of objects (tags) of each type.
- What is our stock worth?
- How much did we sell to this customer in September?
- Show sales, open invoices and orders for customers 10003, 10009 and 10012.
- Give me an overview of this customer: what they owe, and their latest invoices, orders and activities.
- Compare suppliers 50 and 60. Show our purchases, unpaid purchase invoices and open purchase orders.
- How much do we owe this supplier? Show me their latest purchase invoices and purchase orders.
- Show me the sales price of item 2007 and how many we have in each warehouse.
- Show me transaction ARVE.286.
- Is the closing entry for 2025 done? How much of the profit still has to be moved to the previous years' profit?
- Reverse transaction 2025.17 on 1 January.
- Save sales invoice 728 as a PDF.
- What do the notes on supplier 50 say about delivery times and the minimum order?
- Give me all unpaid sales invoices in Excel.
- Which returned goods are not credited yet? Show the quantities and amounts without VAT for the last 12 months.
- Month-end check for December: list the sales invoices, purchase invoices, deliveries, goods receipts, receipts, payments and expense claims that are not confirmed. Then the orders that are delivered but not invoiced, and the goods received without a purchase invoice.

The Excel file contains all matching rows or groups, even when the chat shows only the first three. If there are too many rows, the connector says so and makes no file: ask for a shorter period.

Ask for one document as a PDF or one attached file by name. The file size limit is 25 MB. If you need a newer version of Books, the connector tells you. PDFs are available for sales invoices, sales orders, quotations and purchase invoices. **When Books creates a sales invoice PDF, it marks the invoice as printed.** Your AI app may ask for approval before downloading the file. The connector itself does not ask. The connector keeps the file contents out of the chat.

Your AI also reads the notes tab of a contact, and the notes and file names under the paperclip of a contact, item or document. It cannot write notes.

With the hosted connector, open the link in the chat and select **Download**. **Anyone with the link can download the file for up to 10 minutes.** Keep the link private. The server holds up to five files per connection in memory. Older links can expire sooner to make room. Signing out ends all your links for that connection.

The local connector or plugin saves the file in the **Excellent Books** folder under **Downloads**. If you have no Downloads folder, it uses your home folder. The chat shows the path.

Ask in any language. The connector finds the right report or register itself. If an answer looks like it came from the wrong report, ask again and name what you want.

With several companies, the AI names the company in every answer or, if your question leaves it open, lists the configured names and asks which one you mean.

## Whose rights apply

The connector works as your own Excellent Books user: the one you signed in as with MyStandard, or the one saved on the Connect Excellent Books page. It sees and changes only what that user may see and change, and Excellent Books checks those rights on every call. Each person uses their own Excellent Books user.

## Your company’s approval rules

Company approvals require Excellent Books 8.5.56 build 1381 or newer.

Ask “What is waiting for my approval?” You can also see these tasks when you ask what needs your attention today. To check one document, ask “Who needs to approve purchase invoice 482?” The answer shows the people involved, their decisions and dates when available.

If a document needs approval, save it without confirming it first. You can ask the AI to send a sales invoice, purchase invoice, sales order or quotation for approval. Review the request on the approval page or in chat if you enabled chat approval. If Books approves a document at once for a sender who may approve it, you can send it on the approval page only. If Books asks you to choose approvers, nothing has been sent yet. Choose from the people Books lists and review the new request.

To decide on a document assigned to you, ask the AI to open it for approval. You cannot send purchase orders or goods receipts for approval here. You can approve or reject them if the task is yours. Payments and HR documents can never be approved or rejected here. Supplier payments stay drafts.

1. On the approval page, check the document, its lines and total, the attached file names and the other approvers. Open the files in Books if you need to check their contents.
2. Read the warning and tick the acknowledgement if the company rule can also confirm the document. Confirmation can create a ledger entry.
3. Choose **Approve** or **Reject**. To leave the task open in Books, choose **Close without deciding**. A yes in chat cannot approve or reject a document.
4. Return to the chat. If the AI stopped waiting, ask it to continue. Check the result. Another person may still need to approve the document.

The connector blocks confirmation of a sales invoice, purchase invoice or sales order if approval is pending, missing or rejected. If you see a warning that approval could not be checked, check the document in Books before you continue. If the result of a decision is uncertain, check in Books before trying again.

If a sales order still needs approval or was rejected, the connector refuses to create an invoice or delivery from it. The same applies to creating a sales order or invoice from a quotation that still needs approval or was rejected. Books also refuses these conversions.

## What approving does

Approving can do more than save a record. Approving (OK) a document does what approving it in Excellent Books does: an invoice is posted to the ledger, a delivery moves stock out, and an order changes the quantities on order. A goods receipt is saved already approved, so stock moves in at once. Confirming an incoming payment lowers the customer invoice's open amount. The preview warns about each of these, and none can be undone through the connector. A supplier payment is saved only as a draft; you order it in Excellent Books.

- A document approval, an incoming payment confirmation or a goods receipt does not go through until you confirm that you understand: by the tick in the approval window or, with chat approval on, by your yes to the preview that shows the warning. The connector does not take the approval off a document or mark one invalid.
- It does not delete anything. Delete in Excellent Books.
- It does not change settings blocks, access rights, logins, licences, timed jobs, queues, server registers, histories, or the registers Books keeps itself (open invoices, prepayments, stock status).
- Of the transactions, it creates manual journal entries and changes only those still made by hand; a transaction Books made from a document is never changed. It can reverse a manual entry: a new entry with debit and credit swapped, on the date you name.
- It does not set or clear posting and status ticks other than the approval, such as a stock movement's sent tick or a production's finished tick. Set those in Excellent Books.
- Another user can change a document between the final check and saving its approval. The connector checks it again after saving; if it reports a change, open the document in Excellent Books and correct it there.
- On a supplier payment draft, it can write the payment mode, date, comment, invoice and amount. Order it and mark it done in Excellent Books.
- A sales invoice goes only to a contact marked as a customer.
- Purchase invoice writes require a verified Books build. If the connector cannot verify the build, enter the invoice in Excellent Books.

## Everyday changes

- “Make a sales order from quotation 322.” After you approve the preview, Books creates an unconfirmed order linked to the quotation.
- “Make a sales invoice from quotation 353.” This requires Books 8.5.56 build 1381 or newer. Books creates an unconfirmed invoice for the whole quotation. If the quotation already has an order and no invoice, ask for the invoice from that order. A linked invoice blocks a second invoice unless you have invalidated it.
- “Receive the rest of purchase order 86 into location PL.” Check the quantities and prices before you approve the stock increase.
- “Confirm today's goods receipts.” The preview lists each receipt with its rows. One approval confirms up to 10 receipts, oldest first, and the goods go into stock.
- **Credit note**: ask for a credit note for an invoice. The AI plans it with the invoice number and positive quantities and prices. The connector checks that the invoice is approved and belongs to the same customer, and warns when the credit is more than was invoiced or is still open. An approved credit note is corrected in Excellent Books.
- **Contact person on a confirmed sales invoice**: “Change the contact person on invoice 818 to Mari Maasikas.” Nothing else can change on a confirmed invoice. This requires Books 8.5.56 build 1381 or newer and the access right to show invoices in Excellent Portal.
- **Payment with a bank fee**: give the full amount the customer paid and the fee the bank kept, not the net amount that reached the account. Books books the fee to bank costs.
- **Expense claim from receipts**: give the AI photos or PDFs of the receipts. It prepares one claim with a line per receipt: amount including VAT, VAT, date, supplier and receipt number. The connector fills in the account and VAT code from earlier confirmed claims, and the employee from the MyStandard sign-in. The preview says where each came from. If the connector cannot tell the employee, the AI asks. If earlier claims give no clear answer, the AI asks you. Choose the original files on the approval page; they are attached to the claim. Receipts in different currencies need separate claims. If a receipt is an invoice made out to the company, the AI asks who paid it. An approved claim is not changed through the connector.
- **Activity (call, meeting, to-do)**: give the activity type, the customer and times in 24-hour form, such as 14:30. Marking an activity done is final: Books does not let a done activity be changed or reopened.
- **File on a record, chosen on the approval page**: ask the AI to attach a file to a record, such as a sales order, quotation, invoice, purchase invoice, item, contact, activity or supplier payment draft. The approval page shows the record; choose the file there, then press Approve. The file goes from your browser to the connector, not through the chat. After saving, the connector checks that Excellent Books lists the file, and a file it already lists with the same name and size is not added twice. Open the files of expense claims, goods receipts and journal entries in Excellent Books. Prices do not take files this way.
- **Small file from the chat**: the AI can send a file of up to 5 MB itself, so chat approval works for it when you have switched chat approval on. Many AI apps manage only small files this way. Choose photos, scans and larger files on the approval page.
- **File on your own computer**: when the connector runs on your own computer, give the AI the file's full path. The approval window shows the file's name and size. The connector reads the file again when saving and stops if it has changed. The connector on the web cannot read files on your computer.

## What it does not do, whoever asks

- It does not run reports that could change data or restart the server.
- Passwords, API tokens and private keys are hidden where Excellent Books keeps them: the registers that hold them are refused, fields named like a password, token or key are dropped, and recognisable private-key text is masked in every answer. In notes, the value after a word such as password or PIN is hidden, but one can slip through. A password typed into a comment or message can be shown.
- It does not read or change HR and payroll data.

## Personal data and the GDPR

Answers can contain personal data, such as names, personal ID codes, e-mail addresses, phone numbers and messages. Your company is the controller of that data and decides whether your AI provider may receive it, under the GDPR and your agreements with that provider. If you do not know whether your company has decided this, ask whoever handles data protection there before you accept. You accept the personal data text on the sign-in page (claude.ai and phone) or, for an installed connector, on the Connect Excellent Books page.

## HR and payroll data

HR and payroll data are not available through this connector, and nobody can switch them on. This covers employees, employment contracts, payslips, payroll calculations and payments, absences, work schedules and the TSD form. Look at them in Excellent Books itself.

Salary postings in the general ledger are ordinary transactions and stay readable.

## The AI can be wrong

Like every language model, the AI can misread a question or a report. Ask it which report or register an answer came from, and check important figures in Excellent Books before you act on them, send them on or decide anything based on them.

## Never paste a password into the chat

The hosted connector never asks for your Books password. An installed connector takes it only in its own settings, never in the chat. If a password reaches a chat, change the password in Excellent Books.

## Developers

The developer ZIP from https://booksmcp.excellent.ee/download runs the connector with Python on your own computer, for Claude Code. Its INSTALL.md has every step, the settings and a table of error messages.

## Help

- For how-to questions about Excellent Books, ask your AI to use product help. The optional Excellent Knowledge connector is at https://knowledge.excellent.ee/mcp.
- Questions and problems: info@excellent.ee
