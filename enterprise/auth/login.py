"""Demo-only authentication. Replace with a managed identity provider for production."""
import os
import streamlit as st

USERS = {
    'admin': {'password': os.getenv('DEMO_ADMIN_PASSWORD', ''), 'role': 'Admin'},
    'manager': {'password': os.getenv('DEMO_MANAGER_PASSWORD', ''), 'role': 'Manager'},
    'analyst': {'password': os.getenv('DEMO_ANALYST_PASSWORD', ''), 'role': 'Analyst'},
}

def login():
    st.title('🔐 Demo Login')
    st.caption('Configure DEMO_*_PASSWORD environment variables. No default passwords are shipped.')
    username = st.text_input('Username')
    password = st.text_input('Password', type='password')
    if st.button('Login'):
        account = USERS.get(username)
        expected = account.get('password', '') if account else ''
        if expected and password and password == expected:
            st.session_state.logged_in = True
            st.session_state.user = username
            st.session_state.role = account['role']
            st.success('Login successful')
            st.rerun()
        else:
            st.error('Invalid credentials or demo credentials are not configured.')
