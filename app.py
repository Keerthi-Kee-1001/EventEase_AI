
import streamlit as st

st.set_page_config(
    page_title="EventEase AI",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 EventEase AI")
st.subheader("Your Smart Event Management Assistant")

st.write("Plan, organize and manage events intelligently.")

st.divider()

st.header("Create Your Event")

event_name = st.text_input("Enter Event Name")

event_type = st.selectbox(
    "Select Event Type",
    ["College Symposium", "Workshop",
     "Wedding", "Birthday", "Conference", "Other"]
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

if st.button("Generate AI Event Plan"):

    if not event_name.strip():
        st.warning("Please enter your event name.")

    else:
        st.success("Your Event Plan is Generated!")

        st.header("📋 Event Overview")
        st.write("Event:", event_name)
        st.write("Type:", event_type)
        st.write("Participants:", participants)
        st.write("Budget: ₹", budget)

        st.header("💰 Budget Allocation")

        allocation = {
            "Venue": 0.30,
            "Food": 0.30,
            "Decoration": 0.15,
            "Marketing": 0.10,
            "Other Expenses": 0.15
        }

        for item, percentage in allocation.items():
            amount = budget * percentage
            st.write(
                f"{item}: ₹{amount:,.2f}"
            )

        st.header("📝 Preparation Checklist")

        tasks = [
            "Finalize event venue",
            "Prepare guest list",
            "Contact vendors",
            "Arrange food and refreshments",
            "Prepare event schedule",
            "Organize event materials",
            "Complete final arrangements"
        ]

        for task in tasks:
            st.checkbox(task)

        st.header("🕒 Sample Event Schedule")

        schedule = [
            "09:00 AM - Registration",
            "09:30 AM - Welcome Address",
            "10:00 AM - Main Event",
            "12:30 PM - Lunch",
            "01:30 PM - Activities",
            "03:30 PM - Closing Ceremony"
        ]

        for item in schedule:
            st.write("•", item)

        st.info(
            "This is an automatically generated "
            "starter plan. Review the budget and "
            "schedule before using them."
        )

