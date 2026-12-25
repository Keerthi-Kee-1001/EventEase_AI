

import streamlit as st

st.set_page_config(
    page_title="EventEase AI",
    page_icon="🎉",
    layout="wide"
)

st.title("🎉 EventEase AI")
st.subheader("Your Intelligent Event Management Agent")

st.write("Your assistant for planning and organizing events.")

# Event-specific planning knowledge
EVENT_TASKS = {
    "College Symposium": [
        "Invite chief guests and speakers",
        "Prepare student registration",
        "Arrange technical equipment",
        "Prepare presentation sessions",
        "Organize certificates and prizes"
    ],
    "Workshop": [
        "Confirm workshop trainer",
        "Prepare learning materials",
        "Arrange computers and equipment",
        "Organize participant registration",
        "Prepare feedback forms"
    ],
    "Wedding": [
        "Prepare guest list",
        "Coordinate catering",
        "Arrange decorations",
        "Confirm photography",
        "Organize guest accommodation"
    ],
    "Birthday": [
        "Prepare invitation list",
        "Order birthday cake",
        "Arrange decorations",
        "Plan games and activities",
        "Organize food and refreshments"
    ],
    "Conference": [
        "Invite speakers",
        "Arrange conference venue",
        "Prepare registration desk",
        "Organize presentations",
        "Arrange refreshments"
    ],
    "Other": [
        "Finalize event requirements",
        "Arrange venue",
        "Contact vendors",
        "Prepare schedule",
        "Confirm arrangements"
    ]
}

# Event form
st.divider()
st.header("📋 Event Requirements")

name = st.text_input("Event Name")

event_type = st.selectbox(
    "Event Type",
    list(EVENT_TASKS.keys())
)

participants = st.number_input(
    "Number of Participants",
    min_value=1,
    value=100
)

budget = st.number_input(
    "Total Budget (₹)",
    min_value=100,
    value=10000
)

if st.button("🤖 Generate Event Plan"):

    if not name.strip():
        st.warning("Please enter an event name.")

    else:
        st.session_state["event"] = {
            "name": name,
            "type": event_type,
            "participants": participants,
            "budget": budget
        }

if "event" in st.session_state:

    event = st.session_state["event"]

    st.divider()
    st.success("Your event plan is ready!")

    st.header("🎯 Event Overview")
    st.write("Event:", event["name"])
    st.write("Category:", event["type"])
    st.write("Participants:", event["participants"])
    st.write("Budget: ₹", event["budget"])

    st.header("💰 Budget Intelligence")

    allocations = {
        "Venue": 0.30,
        "Food": 0.30,
        "Decoration": 0.15,
        "Marketing": 0.10,
        "Other": 0.15
    }

    for category, percentage in allocations.items():
        amount = event["budget"] * percentage
        st.write(f"**{category}:** ₹{amount:,.2f}")

    st.header("📝 Smart Task Generator")

    for task in EVENT_TASKS[event["type"]]:
        st.checkbox(task, key="task_" + task)

    st.header("📅 Suggested Event Schedule")

    schedule = [
        ("09:00 AM", "Registration"),
        ("09:30 AM", "Welcome Address"),
        ("10:00 AM", "Main Event"),
        ("12:30 PM", "Lunch"),
        ("01:30 PM", "Activities"),
        ("03:30 PM", "Closing Ceremony")
    ]

    for time, activity in schedule:
        st.write(f"**{time}** — {activity}")

    st.info(
        "These are suggested plans and estimates. "
        "Review them before confirming arrangements."
    )

    st.divider()


        elif "schedule" in q or "time" in q:
            for time, activity in schedule:
                st.write(time, "-", activity)

        elif "venue" in q or "location" in q:
            st.write(
                "Finalize a venue suitable for",
                event["participants"],
                "participants and your budget."
            )

        else:
            st.write(
                "I can currently help with budget, tasks, "
                "participants, venue and schedule questions."
            )

st.header("💬 EventEase AI Chat Assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask EventEase AI anything...")

if question:
    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    q = question.lower()

    if "budget" in q or "cost" in q:
        answer = (
            f"Your event budget is ₹{event['budget']:,}. "
            "Review venue, food and other expenses."
        )

    elif "task" in q or "work" in q:
        answer = "Your event preparation tasks:\n" + "\n".join(
            "- " + task for task in EVENT_TASKS[event["type"]]
        )

    elif "participant" in q or "people" in q:
        answer = (
            f"You have {event['participants']} planned participants."
        )

    elif "schedule" in q or "time" in q:
        answer = "\n".join(
            f"{time} - {activity}"
            for time, activity in schedule
        )

    elif "venue" in q or "location" in q:
        answer = (
            f"Choose a venue suitable for "
            f"{event['participants']} participants."
        )

    else:
        answer = (
            "I can help with your event budget, "
            "tasks, participants, venue and schedule."
        )

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()

