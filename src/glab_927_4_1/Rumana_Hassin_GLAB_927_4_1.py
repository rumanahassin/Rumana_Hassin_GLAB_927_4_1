# GLAB 927.4.1 - Hands-On Sentiment Analysis With Python

# Import TextBlob to work with text and analyze sentiment.
from textblob import TextBlob


# Reusable function to analyze the sentiment of a given text.
def analyze_sentiment(text):
    # Calculate sentiment once to retrieve both measurements.
    sentiment = TextBlob(text).sentiment

    polarity = sentiment.polarity
    subjectivity = sentiment.subjectivity

    # Classify the sentiment based on its polarity score.
    if polarity > 0:
        category = "Positive"
    elif polarity < 0:
        category = "Negative"
    else:
        category = "Neutral"

    return {
        "polarity": polarity,
        "subjectivity": subjectivity,
        "category": category,
    }


def main() -> None:

    # Task 1: Import and test the TextBlob library

    # Create a sample sentence to confirm TextBlob works.
    sample_text = "TextBlob is successfully installed and ready to use!"

    # Convert the sentence into a TextBlob object.
    blob = TextBlob(sample_text)

    # Display the confirmation message.
    print("Task 1: TextBlob Library Verification")
    print(blob)

    # Task 2: Analyze sentiment in customer feedback

    # Sample customer review.
    customer_review = (
        "I absolutely love this product! "
        "The quality is excellent and it arrived on time."
    )

    # Analyze the review using the reusable function.
    result = analyze_sentiment(customer_review)

    # Display the original review and its sentiment scores.
    print("\nTask 2: Customer Review Sentiment Analysis")
    print("Review:", customer_review)
    print("Polarity:", result["polarity"])
    print("Subjectivity:", result["subjectivity"])
    print("Sentiment Category:", result["category"])

    # Task 3: Analyze sentiment in multiple customer reviews

    # Store customer feedback in a list.
    customer_comments = [
        "The service was fantastic and the staff was very helpful.",
        "I am unhappy with the product quality and delivery was delayed.",
        "The product is okay, but it could be improved.",
        "Amazing experience! I am very satisfied with my purchase."
    ]

    # Analyze each customer comment using the same function.
    print("\nTask 3: Multiple Customer Review Analysis")

    for comment in customer_comments:
        result = analyze_sentiment(comment)

        # Display the comment and its sentiment measurements.
        print("\nCustomer Review:", comment)
        print(f"Polarity: {result['polarity']:.2f}")
        print(f"Subjectivity: {result['subjectivity']:.2f}")
        print(f"Sentiment Category: {result['category']}")

    # Analysis and Observations:
    # The positive reviews received positive polarity scores.
    # The unhappy customer review received a negative score (-0.60).
    # The review saying "okay, but it could be improved" scored
    # positive (0.50), even though it contains mixed feedback.
    #
    # This shows that TextBlob can identify general sentiment,
    # but it may not fully understand context or mixed opinions.
    # A positive classification does not necessarily mean that
    # the customer is completely satisfied.
    # Human review can help interpret ambiguous results.


# Allow the program to run directly as a Python script.
if __name__ == "__main__":
    main()