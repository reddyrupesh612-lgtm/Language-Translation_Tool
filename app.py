
import streamlit as st
import requests
import html

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another.")

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

source = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target = st.selectbox(
    "Select Target Language",
    list(languages.keys()),
    index=1
)

user_text = st.text_area(
    "Enter text to Translate",
    height=150
)

if st.button("Translate Text", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Choose two different languages.")

    elif len(user_text) > 500:
        st.warning("Maximum 500 characters allowed.")

    else:
        try:
            with st.spinner("Translating..."):

                url = "https://translate.googleapis.com/translate_a/single"

                params = {
                    "client": "gtx",
                    "sl": languages[source],
                    "tl": languages[target],
                    "dt": "t",
                    "q": user_text
                }

                response = requests.get(
                    url,
                    params=params,
                    timeout=30
                )

                response.raise_for_status()
                data = response.json()

                result = "".join(
                    part[0] for part in data[0]
                    if part and part[0]
                )

                if result:
                    st.success("Translation successful!")
                    st.subheader("Translated Text")

                    st.text_area(
                        "Translation Result",
                        value=result,
                        height=150
                    )

                    st.code(result)

                else:
                    st.error("No translation received.")

        except requests.RequestException as e:
            st.error(f"Translation service error: {e}")

        except (KeyError, ValueError, TypeError, IndexError):
            st.error("Unable to process translation.")