import imapclient
import pyzmail
from bs4 import BeautifulSoup

def fetch_emails(email, app_password, folder='INBOX', limit=10):
    imap_server = 'imap.gmail.com'
    mail = imapclient.IMAPClient(imap_server, ssl=True)
    mail.login(email, app_password)
    mail.select_folder(folder)

    # Fetch recent email UIDs
    uids = mail.search('ALL')
    latest_uids = uids[-limit:]  # get last 'limit' emails

    emails = []
    for uid in reversed(latest_uids):
        raw_message = mail.fetch([uid], ['BODY[]', 'FLAGS'])
        message = pyzmail.PyzMessage.factory(raw_message[uid][b'BODY[]'])
        
        subject = message.get_subject()
        from_email = message.get_addresses('from')
        
        # Extract email body text
        if message.text_part:
            body = message.text_part.get_payload().decode(message.text_part.charset)
        elif message.html_part:
            html = message.html_part.get_payload().decode(message.html_part.charset)
            soup = BeautifulSoup(html, "html.parser")
            body = soup.get_text()
        else:
            body = ""
        
        emails.append({
            'subject': subject,
            'from': from_email,
            'body': body
        })
    mail.logout()
    return emails


if __name__ == "__main__":
    EMAIL = 'alokaher31@gmail.com'
    APP_PASSWORD = 'ijls hxus wnsl oemx'

    emails = fetch_emails(EMAIL, APP_PASSWORD, limit=5)
    for i, e in enumerate(emails):
        print(f"Email {i+1}")
        print(f"Subject: {e['subject']}")
        print(f"From: {e['from']}")
        print(f"Body snippet: {e['body'][:100]}")
        print('---')
