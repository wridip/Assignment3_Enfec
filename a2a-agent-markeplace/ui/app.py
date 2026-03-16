import streamlit as st
import requests

API = "http://localhost:8000/api/agents"

st.title("A2A Agent Marketplace")

tab1, tab2 = st.tabs(["Agent Directory", "Send Task"])


# ----------------------
# Agent Directory
# ----------------------

with tab1:

    st.header("Registered Agents")

    res = requests.get(f"{API}/list")

    agents = res.json()

    for agent in agents:

        st.subheader(agent["name"])
        st.write(agent["description"])
        st.write("Capabilities:", agent["capabilities"])
        st.write("Endpoint:", agent["endpoint_url"])
        st.divider()


# ----------------------
# Send Task
# ----------------------

with tab2:

    st.header("Send Task")

    agents = requests.get(f"{API}/list").json()

    capabilities = []
    for agent in agents:
        capabilities.extend(agent["capabilities"])

    capability = st.selectbox("Capability", list(set(capabilities)))

    user_input = st.text_area("Task Input")

    if st.button("Send Task"):

        payload = {
            "capability": capability,
            "input": user_input
        }

        with st.spinner("Sending task to agent..."):
            res = requests.post(f"{API}/run", json=payload)

        try:

            data = res.json()

            if data["status"] == "success":
                st.success(f"Result: {data['result']}")
            else:
                st.error(data["error"])

        except:
            st.error("Server returned non-JSON response")
            st.write(res.text)