
# GLAB 927.4.1 - Hands-On Sentiment Analysis With Python

## Project Overview

This lab explores how Python and TextBlob can analyze
customer feedback to identify positive, negative, and
neutral sentiment.

The program calculates polarity and subjectivity scores
and uses a reusable function to classify customer feedback
based on its polarity.

## Tools Used

- Python 3.13
- TextBlob
- uv
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
Rumana_Hassin_GLAB_927_4_1/
├── src/
│   └── glab_927_4_1/
│       ├── __init__.py
│       └── Rumana_Hassin_GLAB_927_4_1.py
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

## Tasks Completed

### Task 1: Import TextBlob

Installed TextBlob and verified that the library works.

### Task 2: Analyze a Customer Review

Analyzed a positive customer review and calculated:

- Polarity: 0.8125
- Subjectivity: 0.8
- Sentiment Category: Positive

### Task 3: Analyze Multiple Reviews

Used a Python list, a for loop, and a reusable sentiment
analysis function to analyze four customer reviews.

| Customer Feedback | Polarity | Subjectivity | Category |
|---|---:|---:|---|
| Fantastic service | 0.30 | 0.60 | Positive |
| Unhappy with product quality | -0.60 | 0.90 | Negative |
| Okay, but could be improved | 0.50 | 0.50 | Positive |
| Amazing experience | 0.70 | 0.95 | Positive |

## Sentiment Analysis Function

The `analyze_sentiment()` function calculates polarity
and subjectivity from a single sentiment calculation.

The function returns three values:

- Polarity: Ranges from -1 to +1.
- Subjectivity: Ranges from 0 (objective) to 1 (subjective).
- Sentiment Category: Positive, Negative, or Neutral.

The sentiment category is determined using the following rules:

- Polarity greater than 0: Positive
- Polarity less than 0: Negative
- Polarity equal to 0: Neutral

Using a reusable function reduces repeated code and makes
the program easier to maintain.

## How to Run

### Install Dependencies

From the project folder, run:

```bash
uv sync --locked
```

### Option 1: Run the Python Script

```bash
uv run python src/glab_927_4_1/Rumana_Hassin_GLAB_927_4_1.py
```

### Option 2: Run the Application Entry Point

```bash
uv run glab-927-4-1
```

Both execution methods produce the same results.

### Windows Troubleshooting

If uv encounters hardlink or file compatibility issues
on Windows, use copy mode:

```bash
uv sync --locked --link-mode=copy
uv run --link-mode=copy glab-927-4-1
```

## Testing and Validation

The program was tested using both direct Python execution
and the configured application entry point.

The reusable sentiment analysis function was also tested
independently to verify all three sentiment categories.

| Test Sentence | Polarity | Subjectivity | Category |
|---|---:|---:|---|
| I love this product. | 0.50 | 0.60 | Positive |
| I hate this product. | -0.80 | 0.90 | Negative |
| The table is made of wood. | 0.00 | 0.00 | Neutral |

All three classification tests produced the expected results.

## Analysis and Observations

The positive customer reviews received positive polarity
scores, while the unhappy customer review received a
negative score of -0.60.

However, the review saying "okay, but it could be improved"
received a positive polarity score of 0.50, even though
it contains mixed feedback.

This shows that TextBlob can identify general sentiment,
but it may not fully understand context or mixed opinions.

In a business setting, relying only on polarity scores
could cause customer concerns to be overlooked. Human
review can help interpret ambiguous feedback and identify
areas that need improvement.

## What I Learned

I learned how to use TextBlob to calculate sentiment
scores and how Python loops and reusable functions can
automate the analysis of multiple customer reviews.

I also learned how to organize a Python application using
a main function, configure an application entry point,
and test individual functions independently.

This lab helped me understand both the benefits and
limitations of automated sentiment analysis when
evaluating customer feedback.
