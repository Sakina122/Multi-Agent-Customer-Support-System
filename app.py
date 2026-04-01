# app.py
import streamlit as st
from main import handle_query

# Page config
st.set_page_config(
    page_title="Customer Support AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ---------------- #
st.sidebar.title("🤖 Support Dashboard")

# ---------------- MAIN UI ---------------- #
st.title("💬 Customer Support Assistant")
st.caption("Smart AI assistant for your e-commerce store")

# Initialize session
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- FUNCTION ---------------- #
def process_query(query):
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    # Get response
    result = handle_query(query)
    response = result["response"]

    # Add bot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

# ---------------- QUICK BUTTONS ---------------- #
st.markdown("### ⚡ Quick Actions")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Return Policy"):
        process_query("Return Policy")
    if st.button("Refund Policy"):
        process_query("Refund Policy")
    if st.button("Exchange Policy"):
        process_query("Exchange Policy")

with col2:
    if st.button("Shipping Policy"):
        process_query("Shipping Policy")
    if st.button("Cancellation Policy"):
        process_query("Cancellation Policy")
    if st.button("Damaged Item"):
        process_query("Damaged or Defective Items")

with col3:
    if st.button("Contact Support"):
        process_query("Contact Support")
    if st.button("Order Tracking"):
        process_query("Track my order")
    if st.button("Product Availability"):
        process_query("Is product available?")

# ---------------- CHAT DISPLAY ---------------- #
st.markdown("---")
chat_container = st.container()
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- CHAT INPUT ---------------- #
user_input = st.chat_input("Type your message here...")
if user_input:
    process_query(user_input)
    # Streamlit >=1.24 automatically rerenders