import pandas as pd
import random

# Positive sentiment templates
positive_templates = [
    "I love this product, it's amazing!",
    "Great experience, highly recommend.",
    "This is fantastic, exceeded my expectations.",
    "Absolutely wonderful, will buy again.",
    "Perfect quality and service.",
    "I'm so happy with this purchase.",
    "Outstanding performance, five stars.",
    "Best thing I've ever bought.",
    "Incredible value for money.",
    "Highly satisfied with the results."
]

# Negative sentiment templates
negative_templates = [
    "This is terrible, waste of money.",
    "Worst purchase ever.",
    "Completely disappointed.",
    "Poor quality, not worth it.",
    "Awful experience, never again.",
    "Hate this, total failure.",
    "Bad design and functionality.",
    "Regret buying this.",
    "Useless product.",
    "Very unhappy with the service."
]

# Generate 500 positive samples
positive_samples = []
for _ in range(500):
    text = random.choice(positive_templates)
    positive_samples.append({'text': text, 'label': 1})

# Generate 500 negative samples
negative_samples = []
for _ in range(500):
    text = random.choice(negative_templates)
    negative_samples.append({'text': text, 'label': 0})

# Combine and shuffle
all_samples = positive_samples + negative_samples
random.shuffle(all_samples)

# Create DataFrame
df = pd.DataFrame(all_samples)

# Save to CSV
df.to_csv('train.csv', index=False)

print("Dataset generated and saved to train.csv")
