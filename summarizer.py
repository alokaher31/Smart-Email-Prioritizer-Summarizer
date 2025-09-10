from transformers import pipeline

# Load summarization pipeline once
summarizer = pipeline("summarization")

def summarize_email(text):
    # Limit input length for summarizer (usually max 1024 tokens)
    if len(text) > 1000:
        text = text[:1000]
    summary = summarizer(text, max_length=60, min_length=20, do_sample=False)
    return summary[0]['summary_text']
