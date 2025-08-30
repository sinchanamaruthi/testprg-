import streamlit as st
from supabase import create_client

# Supabase credentials (from your Supabase project → Settings → API)
url = "https://vxoqldbrpewebofqudkv.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZ4b3FsZGJycGV3ZWJvZnF1ZGt2Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTY1MzUxMzMsImV4cCI6MjA3MjExMTEzM30.YS2f2DeWSEIfMeLEELfZbY12luc1CcVh4nsubi4vdz0"

supabase = create_client(url, key)

st.title("Streamlit + Supabase Demo 🚀")

# Add user
with st.form("user_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    submitted = st.form_submit_button("Add User")

    if submitted and name and email:
        data = supabase.table("users").insert({"name": name, "email": email}).execute()
        st.success(f"User {name} added!")

# Show users
st.subheader("Users in DB")
users = supabase.table("users").select("*").execute()
for u in users.data:
    st.write(f"{u['id']}: {u['name']} ({u['email']})")
