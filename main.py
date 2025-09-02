import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# 1. Load dataset (new file path on Desktop)
file_path = r"C:\Users\dell\Desktop\youtube.csv"
df = pd.read_csv(file_path, encoding="ISO-8859-1")

print("Dataset loaded successfully")
print("Initial rows:", df.shape[0])

# 2. Preview data
print("\nFirst 5 rows:")
print(df.head())

print("\nAvailable columns:", df.columns.tolist())


# 3. Missing values check
print("\nMissing values per column:")
print(df.isna().sum())

# 4. Sentiment Analysis
analyzer = SentimentIntensityAnalyzer()

# Function for sentiment scoring
def get_sentiment(text):
    if pd.isna(text):
        return None
    score = analyzer.polarity_scores(str(text))
    return score['compound']

# Apply sentiment on video titles
if 'title' in df.columns:
    df['title_sentiment'] = df['title'].apply(get_sentiment)

# Apply sentiment on tags
if 'tags' in df.columns:
    df['tags_sentiment'] = df['tags'].apply(get_sentiment)

# Categorize sentiment
def categorize(score):
    if score is None:
        return "neutral"
    elif score > 0.05:
        return "positive"
    elif score < -0.05:
        return "negative"
    else:
        return "neutral"

# Title sentiment labels
if 'title_sentiment' in df.columns:
    df['title_sentiment_label'] = df['title_sentiment'].apply(categorize)

# Tags sentiment labels
if 'tags_sentiment' in df.columns:
    df['tags_sentiment_label'] = df['tags_sentiment'].apply(categorize)

# Sentiment distribution
if 'title_sentiment_label' in df.columns:
    print("\nTitle sentiment distribution (counts):")
    print(df['title_sentiment_label'].value_counts())
    print("\nTitle sentiment distribution (percentage):")
    print((df['title_sentiment_label'].value_counts(normalize=True) * 100).round(2))

if 'tags_sentiment_label' in df.columns:
    print("\nTags sentiment distribution (counts):")
    print(df['tags_sentiment_label'].value_counts())
    print("\nTags sentiment distribution (percentage):")
    print((df['tags_sentiment_label'].value_counts(normalize=True) * 100).round(2))

# 5. Save updated dataset with sentiments
cleaned_path = r"d:\youtube analysis\youTube_cleaned.csv"
df.to_csv(cleaned_path, index=False, encoding="utf-8-sig")

print(f"\nDataset with sentiment columns saved at: {cleaned_path}")









