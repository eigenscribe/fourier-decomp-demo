import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils import (
    calculate_fourier_coefficients,
    generate_fourier_series,
    square_wave,
    triangle_wave,
    sawtooth_wave
)

def render_theory_section():
    st.header("📚 Fourier Series Theory")
    
    st.markdown(r"""
    ### What is a Fourier Series?
    
    A Fourier series is a way to represent a periodic function as the sum of simple sine and cosine waves.
    The mathematical representation in trigonometric form is:

    $f(t) = \frac{a_0}{2} + \sum_{n=1}^{\infty} \left[a_n\cos\left(\frac{n\pi t}{L}\right) + b_n\sin\left(\frac{n\pi t}{L}\right)\right]$

    where:
    - $a_0$, $a_n$, and $b_n$ are the Fourier coefficients
    - $L$ is half the period
    - $n$ represents the harmonic number

    ### Complex Form
    
    The Fourier series can also be expressed using complex exponentials:

    $f(t) = \sum_{n=-\infty}^{\infty} c_n e^{in\omega t}$

    where:
    - $c_n$ are the complex Fourier coefficients
    - $\omega = \frac{\pi}{L}$ is the fundamental frequency
    - $e^{i\theta} = \cos(\theta) + i\sin(\theta)$ (Euler's formula)

    The relationship between the two forms:
    - $c_0 = \frac{a_0}{2}$
    - For $n > 0$: $c_n = \frac{a_n - ib_n}{2}$
    - For $n < 0$: $c_n = \frac{a_{|n|} + ib_{|n|}}{2}$
    """)

    st.markdown("""
    ### Key Concepts:
    1. **Periodicity**: The function repeats every 2L units
    2. **Harmonics**: Higher frequency components (n > 1)
    3. **Convergence**: More terms = better approximation
    4. **Complex Form**: Often simpler for theoretical analysis
    """)

def render_interactive_demo():
    st.header("🎮 Interactive Fourier Series Demo")
    
    # Signal selection
    signal_type = st.selectbox(
        "Select Signal Type",
        ["Square Wave", "Triangle Wave", "Sawtooth Wave"]
    )
    
    # Parameters
    n_terms = st.slider("Number of Terms", 1, 20, 5)
    period = st.slider("Period", 1.0, 10.0, 2*np.pi)
    
    # Generate data
    t = np.linspace(-period, period, 1000)
    
    if signal_type == "Square Wave":
        f = square_wave
    elif signal_type == "Triangle Wave":
        f = triangle_wave
    else:
        f = sawtooth_wave
    
    # Calculate Fourier series
    a0, an, bn = calculate_fourier_coefficients(f, period, n_terms)
    fourier_sum = generate_fourier_series(a0, an, bn, t, period/2)
    
    # Plot
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t, y=f(t), name="Original Signal"))
    fig.add_trace(go.Scatter(x=t, y=fourier_sum, name="Fourier Approximation"))
    
    fig.update_layout(
        title="Signal vs Fourier Approximation",
        xaxis_title="Time",
        yaxis_title="Amplitude",
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_signal_decomposition():
    st.header("🔍 Signal Decomposition")
    
    st.markdown("""
    See how a signal is built up from individual sinusoidal components.
    """)
    
    # Parameters
    signal_type = st.selectbox(
        "Select Signal Type",
        ["Square Wave", "Triangle Wave", "Sawtooth Wave"]
    )
    
    n_terms = st.slider("Number of Components", 1, 10, 3)
    period = 2*np.pi
    
    t = np.linspace(-period, period, 1000)
    
    if signal_type == "Square Wave":
        f = square_wave
    elif signal_type == "Triangle Wave":
        f = triangle_wave
    else:
        f = sawtooth_wave
    
    a0, an, bn = calculate_fourier_coefficients(f, period, n_terms)
    
    # Individual components plot
    fig = go.Figure()
    
    # Add original signal
    fig.add_trace(go.Scatter(x=t, y=f(t), name="Original Signal"))
    
    # Add components
    colors = ['rgb(31, 119, 180)', 'rgb(255, 127, 14)',
              'rgb(44, 160, 44)', 'rgb(214, 39, 40)']
    
    for i in range(n_terms):
        component = (an[i] * np.cos((i + 1) * np.pi * t / (period/2)) +
                    bn[i] * np.sin((i + 1) * np.pi * t / (period/2)))
        fig.add_trace(go.Scatter(
            x=t,
            y=component,
            name=f"Component {i+1}",
            line=dict(color=colors[i % len(colors)])
        ))
    
    fig.update_layout(
        title="Signal Components",
        xaxis_title="Time",
        yaxis_title="Amplitude",
        height=600
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_practice_section():
    st.header("✏️ Practice Section")
    
    st.markdown("""
    ### Exercise: Predict the Effect
    
    Try to predict how changing the number of terms will affect the approximation:
    1. Start with a small number of terms
    2. Observe the approximation
    3. Increase the terms and notice the improvement
    """)
    
    # Interactive exercise
    n_terms = st.slider("Number of Terms (Practice)", 1, 30, 1)
    t = np.linspace(-2*np.pi, 2*np.pi, 1000)
    
    # Calculate and plot
    a0, an, bn = calculate_fourier_coefficients(square_wave, 2*np.pi, n_terms)
    fourier_sum = generate_fourier_series(a0, an, bn, t, np.pi)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t, y=square_wave(t), name="Target Signal"))
    fig.add_trace(go.Scatter(x=t, y=fourier_sum, name="Your Approximation"))
    
    fig.update_layout(
        title="Practice: Square Wave Approximation",
        xaxis_title="Time",
        yaxis_title="Amplitude",
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Feedback based on number of terms
    if n_terms < 5:
        st.info("Try increasing the number of terms to improve the approximation!")
    elif n_terms < 10:
        st.success("Notice how the approximation gets better!")
    else:
        st.success("Excellent! The approximation is getting very close to the original signal.")
