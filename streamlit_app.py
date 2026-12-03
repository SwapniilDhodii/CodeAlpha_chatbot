import streamlit as st

from chatbot import FAQChatbot

st.set_page_config(page_title="TechStore FAQ Chatbot", page_icon=":material/chat:")


@st.cache_resource
def load_chatbot() -> FAQChatbot:
    return FAQChatbot()


bot = load_chatbot()

st.title("TechStore FAQ Chatbot")
st.caption("Ask a question about shipping, returns, orders, payments, or warranties.")

st.session_state.setdefault("messages", [])


def submit_question(question: str) -> str:
    answer = bot.get_response(question)["answer"]
    st.session_state.messages.extend(
        [
            {"role": "user", "content": question},
            {"role": "assistant", "content": answer},
        ]
    )
    return answer

with st.sidebar:
    st.subheader("Try a sample question")
    for index, faq in enumerate(bot.faqs):
        question = faq["question"]
        if st.button(question, key=f"faq_{index}", width="stretch"):
            submit_question(question)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if question := st.chat_input("Type your question"):
    answer = submit_question(question)
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        st.markdown(answer)
