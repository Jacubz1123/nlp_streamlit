import streamlit as st
import nltk
nltk.download('wordnet')
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re

def clean_text(text):
    # Keeping only text and digits
    text = re.sub(r"[^A-Za-z0-9]", " ", text)

    # Removes whitespaces / possessive 's
    text = re.sub(r"\'s", " ", text)

    # Removing links if any
    text = re.sub(r"http\S+", " link ", text)

    # Removes punctuations and numbers
    text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)

    # Splitting text
    text = text.split()

    # Lemmatizer
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
    text = " ".join(lemmatized_words)

    return text

st.title("Sentiment Analysis App")
st.subheader("Enter some text below to analyze its sentiment.")

text = st.text_area("Type your text here:")

if st.button("Analyze"):
    cleaned_text = clean_text(text)

    blob = TextBlob(cleaned_text)
    result = blob.sentiment.polarity

    if result > 0:
        custom_emoji = ':blush:'
        st.success('Happy : {}'.format(custom_emoji))
    elif result < 0:
        custom_emoji = ':disappointed:'
        st.warning('Sad : {}'.format(custom_emoji))
    else:
        custom_emoji = ':confused:'
        st.info('Confused : {}'.format(custom_emoji))

    st.success("Polarity Score is: {}".format(result))