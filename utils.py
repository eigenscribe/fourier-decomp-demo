import numpy as np
from scipy import integrate

def calculate_fourier_coefficients(f, T, n_terms):
    """Calculate Fourier series coefficients."""
    L = T/2
    t = np.linspace(-L, L, 1000)
    
    a0 = 1/L * integrate.simpson(y=f(t), x=t)
    
    an = []
    bn = []
    
    for n in range(1, n_terms + 1):
        an_integrand = lambda t: f(t) * np.cos(n * np.pi * t / L)
        bn_integrand = lambda t: f(t) * np.sin(n * np.pi * t / L)
        
        an.append(1/L * integrate.simpson(y=an_integrand(t), x=t))
        bn.append(1/L * integrate.simpson(y=bn_integrand(t), x=t))
    
    return a0, np.array(an), np.array(bn)

def generate_fourier_series(a0, an, bn, t, L):
    """Generate Fourier series from coefficients."""
    result = a0/2
    
    for n in range(len(an)):
        result += an[n] * np.cos((n + 1) * np.pi * t / L)
        result += bn[n] * np.sin((n + 1) * np.pi * t / L)
    
    return result

def square_wave(t):
    """Generate square wave."""
    return np.sign(np.sin(t))

def triangle_wave(t):
    """Generate triangle wave."""
    return 2 * np.abs(2 * (t/np.pi - np.floor(t/np.pi + 0.5))) - 1

def sawtooth_wave(t):
    """Generate sawtooth wave."""
    return 2 * (t/np.pi - np.floor(t/np.pi + 0.5))
