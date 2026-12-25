
import streamlit as st

st.set_page_config(
    page_title="EventEase AI",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 EventEase AI")
st.subheader("Your Smart Event Management Assistant")

st.write(
    "Plan, organize and manage your events "
    "with the help of AI."
)

st.divider()

st.header("Create Your Event")

event_name = st.text_input("Enter Event Name")

event_type = st.selectbox(
    "Select Event Type",
    ["College Symposium", "Workshop", "Wedding",
     "Birthday", "Conference", "Other"]
)

participants = st.number_input(
    "Number of Participants",
    min_value=1,
    value=100
)

budget = st.number_input(
    "Your Budget (₹)",
    min_value=100,
    value=10000
)

if st.button("Generate Event Plan"):
    st.success("Your event details are ready!")

    st.write("Event:", event_name)
    st.write("Type:", event_type)
    st.write("Participants:", participants)
    st.write("Budget: ₹", budget)
