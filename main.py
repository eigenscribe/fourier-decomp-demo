import streamlit as st
import numpy as np
import plotly.graph_objects as go
from components import (
    render_theory_section,
    render_interactive_demo,
    render_signal_decomposition,
    render_practice_section
)

st.set_page_config(
    page_title="Fourier Series Decomposition",
    page_icon="🎵",
    layout="wide"
)

# Load custom CSS
with open('.streamlit/style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def main():
    st.title("📊 Interactive Fourier Series Decomposition")
    
    st.markdown("""
    Welcome to this interactive learning experience about Fourier Series Decomposition!
    This tool will help you understand how complex signals can be broken down into
    simple sinusoidal components.
    """)

    # Navigation
    section = st.sidebar.radio(
        "Navigation",
        ["Theory", "Interactive Demo", "Signal Decomposition", "Practice"]
    )

    if section == "Theory":
        render_theory_section()
    elif section == "Interactive Demo":
        render_interactive_demo()
    elif section == "Signal Decomposition":
        render_signal_decomposition()
    else:
        render_practice_section()

    # Footer
    st.markdown("---")
    st.markdown("""
    Created with ❤️ using Streamlit | 
    Mathematical formulas rendered using LaTeX
    """)

if __name__ == "__main__":
    main()
