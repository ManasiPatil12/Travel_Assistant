import streamlit as st
from groq import Groq

client = Groq(
    api_key="YOUR_API_KEY"
)

st.set_page_config(
    page_title="AI Travel Assistant",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Travel Assistant")
st.caption("Your intelligent travel planning companion")

st.sidebar.title("✈️ AI Travel Assistant")
st.sidebar.write("Plan your trip with AI.")

if "messages" not in st.session_state:
    st.session_state.messages = []

destination = st.sidebar.text_input(
    "📍 Enter Travel Destination",
    placeholder="Example: Paris"
)


if st.sidebar.button("🗑️ Clear Chat"):

    st.session_state.messages = []

    st.rerun()


st.sidebar.metric(
    "Conversation Messages",
    len(st.session_state.messages)
)


if len(st.session_state.messages) == 0:

    with st.chat_message(
        "assistant",
        avatar="✈️"
    ):

        st.write(
            "Hello! I'm your AI Travel Assistant. "
            "Tell me your destination and ask me anything "
            "about your trip."
        )


for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="👤" if message["role"] == "user" else "✈️"
    ):

        st.write(message["content"])


prompt = st.chat_input(
    "Ask about hotels, food, attractions, itinerary..."
)


if prompt:

    
    if not destination.strip():

        st.warning(
            "Please enter a travel destination "
            "in the sidebar first."
        )

        st.stop()

    
    if not prompt.strip():

        st.warning(
            "Please enter a valid travel question."
        )

        st.stop()

    # -------------------------------
    # Save user's message
    # -------------------------------
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    
    with st.chat_message(
        "user",
        avatar="👤"
    ):

        st.write(prompt)

    
    system_prompt = f"""
You are an intelligent and friendly AI Travel Assistant.

The user's selected travel destination is:
{destination}

Help the user with travel-related questions about this destination.

You can provide:
- Tourist attractions
- Places to visit
- Hotels and accommodation
- Local food
- Restaurants
- Travel tips
- Transportation suggestions
- Activities
- Trip planning
- Day-by-day itineraries
- Budget travel suggestions

Always consider the selected destination when answering.

Maintain the conversation context and remember previous
messages in the current conversation.

Give practical, clear, and useful travel recommendations.

Do not claim that hotel availability, prices, bookings,
flight availability, or opening hours are confirmed.
Advise the user to verify current information before travelling.
"""


    api_messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    

    for msg in st.session_state.messages:

        api_messages.append(msg)

    
    with st.chat_message(
        "assistant",
        avatar="✈️"
    ):

        with st.spinner("Planning your trip..."):

            response = client.chat.completions.create(

                model="llama-3.3-70b-versatile",

                messages=api_messages
            )

            
            answer = response.choices[0].message.content

            
            st.write(answer)

    
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )


if st.session_state.messages:

    chat_text = ""

    
    for msg in st.session_state.messages:

        chat_text += (
            f"{msg['role'].upper()}:\n"
            f"{msg['content']}\n\n"
        )

    
    st.sidebar.download_button(

        label="⬇️ Download Conversation",

        data=chat_text,

        file_name="travel_conversation.txt",

        mime="text/plain"
    )