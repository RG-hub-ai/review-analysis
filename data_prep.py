import emoji

def clean_review_text(review):
    
    # Covert text to lowercase
    review = review.lower() 

    # Remove emojis with text
    review = emoji.demojize(review)
    
    return review