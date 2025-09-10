from fetch_emails import fetch_emails
from preprocess import clean_text
import joblib
from summarizer import summarize_email

EMAIL = 'your_email@gmail.com'
APP_PASSWORD = 'your_app_password_here'

def main():
    # Step 1: Fetch emails
    emails = fetch_emails(EMAIL, APP_PASSWORD, limit=10)
    
    # Step 2: Load classifier
    model = joblib.load('email_classifier.pkl')
    
    # Step 3: Process each email
    processed_emails = []
    for email in emails:
        combined_text = email['subject'] + ' ' + email['body']
        cleaned = clean_text(combined_text)
        category = model.predict([cleaned])[0]
        summary = summarize_email(email['body'])
        
        processed_emails.append({
            'subject': email['subject'],
            'from': email['from'],
            'category': category,
            'summary': summary
        })
    
    # Step 4: Prioritize (urgent > social > spam)
    priority_order = {'urgent': 0, 'social': 1, 'spam': 2}
    processed_emails.sort(key=lambda x: priority_order.get(x['category'], 3))
    
    # Step 5: Print results
    for e in processed_emails:
        print(f"Subject: {e['subject']}")
        print(f"From: {e['from']}")
        print(f"Category: {e['category']}")
        print(f"Summary: {e['summary']}")
        print('---')

if __name__ == "__main__":
    main()
