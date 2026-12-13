"""CIS 211 Project #1: AI-assisted learning portfolio."""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="L.H. | Learning Portfolio", page_icon="📘", layout="centered")


def home_page():
    st.title("Learning Portfolio")
    st.caption("A student learning portfolio presented under the public alias L.H.")
    st.write(
        "Welcome to my learning portfolio. This website shares some of the skills I have been "
        "developing in CIS 211 and examples of projects I have worked on throughout the course. "
        "I am building my understanding of Python, problem-solving, and how code can be used to "
        "create useful applications. Visitors can explore my earlier coursework and try a fictional "
        "campus event budget planner. My goal is to keep learning, improve my coding skills, and "
        "become more confident explaining how an application works."
    )

    st.subheader("Skills I am developing")
    skills = ["Python basics", "Lists and dictionaries", "Functions and calculations", "Streamlit interfaces", "Testing and debugging"]
    # A loop keeps the skills display connected to one editable Python list.
    for skill in skills:
        st.write(f"• {skill}")

    st.subheader("Profile")
    profile = {
        "Course": "CIS 211 — Internet and Emerging Technologies",
        "Learning focus": "Python and interactive applications",
        "Current goal": "Build, test, and explain useful programs",
    }
    # The dictionary pairs each profile label with the value shown to visitors.
    for label, value in profile.items():
        st.write(f"**{label}:** {value}")


def coursework_page():
    st.title("Coursework Showcase")
    st.write("These examples describe two earlier CIS 211 projects and the skills I practiced while completing them.")

    st.subheader("Lab 4: Student Wellness Club")
    st.write(
        "For Lab 4, I worked on a Student Wellness Club project. The assignment gave me practice organizing "
        "information for a small club-related application and presenting it in a clear way. I used Python "
        "structures and Streamlit elements to arrange the information for someone visiting the page. "
        "One thing I learned was how the pieces of a Python program work together to make information easier "
        "to follow in an interactive web app."
    )

    st.subheader("Lab 5: Bright Bakery")
    st.write(
        "For Lab 5, I worked on a Bright Bakery project that involved displaying bakery items and calculating "
        "an order total. The project used Python variables, functions, conditions, and calculations to work "
        "with prices and order details. I practiced applying rules such as delivery charges and discounts "
        "based on an order amount. I learned that it is important to check the conditions and calculations "
        "carefully so the customer sees the correct total."
    )


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional classroom estimate only. No bookings, payments, or visitor records are saved.")

    attendees = st.number_input("Attendees", min_value=1, max_value=200, value=20, step=1)
    package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room", list(ROOM_FEES.keys()))
    budget = st.number_input(
        "Budget ($)", min_value=0.0, max_value=2000.0, value=100.0,
        step=0.01, format="%.2f"
    )
    show_chart = st.checkbox("Show cost chart", value=True)

    result = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, result["total"])

    left, right = st.columns(2)
    with left:
        st.write(f"Refreshment subtotal: ${result['subtotal']:.2f}")
        st.write(f"Refreshment discount: ${result['discount']:.2f}")
        st.write(f"Room fee: ${result['room_fee']:.2f}")
    with right:
        st.metric("Total estimate", f"${result['total']:.2f}")
        st.metric("Remaining budget", f"${remaining:.2f}")

    # A zero balance is still within budget because the comparison is inclusive.
    if remaining >= 0:
        st.success("Within budget")
    else:
        st.warning("Over budget")

    # The table and chart share two real cost components; the total is not counted twice.
    components = {
        "Component": ["Refreshments after discount", "Room"],
        "Cost ($)": [round(result["subtotal"] - result["discount"], 2), result["room_fee"]],
    }
    st.subheader("Cost components")
    st.dataframe(components, hide_index=True, use_container_width=True)
    if show_chart:
        st.bar_chart(components, x="Component", y="Cost ($)")

    with st.expander("How this estimate works"):
        st.write(
            "The planner uses the fixed classroom rates shown in the assignment. At 50 or more attendees, "
            "the refreshments receive a 10% discount. The room fee is a flat amount and is added after "
            "the refreshment discount. A zero balance means the budget exactly covers the estimate. "
            "No tax or other charges are added."
        )


# Keep the instructor-supplied three-page navigation structure.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
