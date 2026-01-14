import imaplib

imap = imaplib.IMAP4("localhost", 143)
imap.login("testuser@local.test", "password")

status, mailboxes = imap.list()
print("MAILBOXES:", mailboxes)

imap.select("INBOX")
status, messages = imap.search(None, "ALL")
print("MESSAGES:", messages)

imap.logout()
