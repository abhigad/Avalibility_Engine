import streamlit as st
import requests

#A simple UI to call the decision-service and show AVAILABLE / NOT AVAILABLE

#st.title("Rights Availability Engine OLD")

#title = st.text_input("Title", "Friends")
#if st.button("Check"):
#    res = requests.get(
#        "http://localhost:8005/availability",
#        params={"title_name": title}
#    ).json()
#    st.write(res)   


DECISION_URL = "http://localhost:8005/availability"

st.title("Rights Availability Engine")

title_name = st.text_input("Title", "Friends")
territory = st.text_input("Territory", "US")
media = st.text_input("Media", "SVOD")
start = st.text_input("Start Date (YYYY-MM-DD)", "2027-01-01")
end = st.text_input("End Date (YYYY-MM-DD)", "2028-12-31")
exclusivity = st.checkbox("Exclusive", True)

if st.button("Check Availability"):
    res = requests.get(
        DECISION_URL,
        params={
            "title_name": title_name,
            "territory": territory,
            "media": media,
            "start": start,
            "end": end,
            "exclusivity": exclusivity
        }
    ).json()
    st.write("Response from decision-service:")
    st.write(res)
    
    st.subheader(f"Result: {res.get('status')}")
    if "reason" in res:
        st.write(f"Reason: {res.get('reason')}")