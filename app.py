import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# -----------------------
# MODEL FUNCTIONS
# -----------------------
def evolve(s0, p0, f, N=1):
    traj = np.zeros((N+1, 2))
    traj[0] = np.array([s0, p0])
    s, p = s0, p0
    c, d, k = 0, 0, 0

    for t in range(1, N+1):
        s, p, c, d, k = f(s, p)
        traj[t] = np.array([s, p])

    return traj, c, d, k


def make_f(b3, b2, b1, b0, c2, c1, c0, d2, d1, d0, k2, k1, k0):
    def f(s, p):
        t = 1 - s
        q = 1 - p

        # Define functions
        k = lambda p: k2 * p**2 + k1 * p + k0
        c = lambda s: c2 * p**2 + c1 * p + c0
        d = lambda s: d2 * p**2 + d1 * p + d0

        # Transmission dynamics
        V = lambda s: (b3 * s**2) + ((b2 + b1) * s * (1 - s)) + (b0 * (1 - s)**2)
        s_prime = (V(s) * (1 + k(p))) / (1 + V(s) * k(p))
        w_bar = 1 + c(s) * p**2 + 2 * d(s) * p * q
        p_prime = (p**2 * (1 + c(s)) + p * q * (1 + d(s))) / w_bar

        return np.array([s_prime, p_prime, c(s), d(s), k(p)])

    return f


# -----------------------
# STREAMLIT APP
# -----------------------
st.title("Simulation")

st.sidebar.header("Model Parameters")

def num_input(label, default):
    return float(st.sidebar.text_input(label, str(default)))

# Model parameter sliders
st.sidebar.markdown("#### Cultural Transmission Parameters")

b3 = st.sidebar.slider("b₃", 0.0, 1.0, 0.95, 0.001)
b2 = st.sidebar.slider("b₂", 0.0, 1.0, 0.525, 0.001)
b1 = st.sidebar.slider("b₁", 0.0, 1.0, 0.525, 0.001)
b0 = st.sidebar.slider("b₀", 0.0, 1.0, 0.0, 0.001)


st.sidebar.markdown(r"#### AA Selection: $c_2s^2+c_1s+c_0$")

col_c1, col_c2, col_c3 = st.sidebar.columns(3)
with col_c1:
    c2 = st.number_input("c₂", value=0.0)
with col_c2:
    c1 = st.number_input("c₁", value=0.0)
with col_c3:
    c0 = st.number_input("c₀", value=0.1)

st.sidebar.markdown(r"#### Aa Selection: $d_2s^2 + d_1s + d_0$")

col_d1, col_d2, col_d3 = st.sidebar.columns(3)
with col_d1:
    d2 = st.number_input("d₂", value=0.0)
with col_d2:
    d1 = st.number_input("d₁", value=0.0)
with col_d3:
    d0 = st.number_input("d₀", value=-0.01)
    
st.sidebar.markdown(r"#### S1 Selection: $k_2p^2 + k_1p + k_0$")

col_k1, col_k2, col_k3 = st.sidebar.columns(3)
with col_k1:
    k2 = st.number_input("k₂", value=0.0)
with col_k2:
    k1 = st.number_input("k₁", value=0.0)
with col_k3:
    k0 = st.number_input("k₀", value=-0.01)

# c2 = num_input("c₂", 0)
# c1 = num_input("c₁", 0)
# c0 = num_input("c₀", 0.1)

# d2 = num_input("d₂", 0)
# d1 = num_input("d₁", 0)
# d0 = num_input("d₀", -0.1)

# k2 = num_input("k₂", 0)
# k1 = num_input("k₁", 0)
# k0 = num_input("k₀", -0.1)


# Initial conditions and runtime
s0 = st.sidebar.slider("Initial s₀", 0.0, 1.0, 0.5, 0.001)
p0 = st.sidebar.slider("Initial p₀", 0.0, 1.0, 0.5, 0.001)
N_gen = st.sidebar.number_input("Number of Steps", 10, 5000, 1000)

# Run simulation
f = make_f(b3, b2, b1, b0, c2, c1, c0, d2, d1, d0, k2, k1, k0)
traj, c_val, d_val, k_val = evolve(s0, p0, f, N_gen)

s_traj = traj[:, 0]
p_traj = traj[:, 1]

# -----------------------
# PLOTS
# -----------------------
st.subheader("System Trajectories")

st.markdown(f"""
**Final Values**  

$s = {s_traj[-1]:.4f}$, $\,\,p = {p_traj[-1]:.4f}$ 

$c(s) = {c_val:.4f}$, $\,\,d(s) = {d_val:.4f}$

$ k(p) = {k_val:.4f}$
""")

st.markdown("**Trajectory Over Time**")
fig, ax = plt.subplots()
ax.plot(range(N_gen+1), s_traj, label="s(t)", color="blue")
ax.plot(range(N_gen+1), p_traj, label="p(t)", color="orange")
ax.set_xlabel("Time (generations)")
ax.set_ylabel("State value")
ax.set_xlim(0, N_gen)
ax.set_ylim(0, 1)
ax.legend()
ax.grid(True)
st.pyplot(fig)

st.markdown("**Phase Portrait: p vs s**")
fig2, ax2 = plt.subplots()
ax2.plot(s_traj, p_traj, color="purple")
ax2.set_xlabel("s")
ax2.set_ylabel("p")
ax2.grid(True)
ax2.set_xlim(0, 1)
ax2.set_ylim(0, 1)
st.pyplot(fig2)

st.markdown("### Model Summary")
st.markdown("""
**Equations:**

$s' = \\frac{V(s)(1 + k(p))}{1 + V(s)k(p)}$
- $p' = \\frac{p^2(1 + c(s)) + p(1 - p)(1 + d(s))}{\\bar{w}}$
- $\\bar{w} = 1 + c(s)p^2 + 2d(s)p(1-p)$
""")

