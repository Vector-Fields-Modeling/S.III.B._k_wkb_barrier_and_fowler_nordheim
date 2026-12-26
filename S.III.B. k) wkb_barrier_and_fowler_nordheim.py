import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

# =============================================================================
# 1. EXACT PHYSICAL CONSTANTS & SYSTEM PARAMETERS
# =============================================================================
e_charge = 1.60217663e-19     # C
m_e = 9.1093837e-31           # kg
hbar = 1.0545718e-34          # J*s
eps_0 = 8.8541878e-12         # F/m

phi_W = 4.5                   # Work function of Tungsten (eV)
r_tip = 0.1e-6                # Cathode apex radius (m)
A_eff = 2 * np.pi * r_tip**2  # Effective hemispherical area = 6.2832e-14 m^2
d_gap = 1.6315e-3             # Inter-electrode gap (m)
m_W = 3.0526e-25              # Tungsten ion mass (kg)

V0 = 50.0e3                   # Initial operational voltage (V)
E_peak = 5.0e11               # Peak electric field at cathode apex (V/m)

R, L, C = 10.0, 2.0e-6, 100.0e-12
alpha = R / (2 * L)
w0 = 1.0 / np.sqrt(L * C)
wd = np.sqrt(w0**2 - alpha**2)
Z0 = np.sqrt(L / C)
tp = np.arctan(wd / alpha) / wd
I_peak = (V0 / (wd * L)) * np.exp(-alpha * tp) * np.sin(wd * tp)

J_lim = 1.0e12
I_max_mA = A_eff * J_lim * 1e3
J_cl_ionic_0 = (4.0 / 9.0) * eps_0 * np.sqrt(2 * e_charge / m_W) * (V0**1.5 / d_gap**2)

# =============================================================================
# 2. EXACT WKB INTEGRAL CALCULATION
# =============================================================================
x_turn_m = phi_W / E_peak

def wkb_transmission(E_field, phi_ev=phi_W):
    xt = phi_ev / E_field
    integral, _ = quad(
        lambda x: np.sqrt(2 * m_e * max(0.0, (phi_ev - E_field * x) * e_charge)) / hbar,
        0.0, xt
    )
    return np.exp(-2.0 * integral)

P_wkb_percent = wkb_transmission(E_peak) * 100.0

# =============================================================================
# 3. STANDALONE FIGURE GENERATION (300 DPI)
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(8.6, 5.0), dpi=100)

x_pm = np.linspace(0, 14, 500)
V_x = np.maximum(0.0, phi_W - E_peak * (x_pm * 1e-12))

ax.plot(x_pm, V_x, color='#00239c', linewidth=2.3,
        label=r'Potential Barrier $V(x) = \phi_W - eEx$')
ax.fill_between(x_pm[x_pm <= x_turn_m * 1e12], 0, V_x[x_pm <= x_turn_m * 1e12],
                color='#00239c', alpha=0.14,
                label=f'WKB Tunneling Region ($P_{{WKB}} = {P_wkb_percent:.2f}\\%$)')
ax.axvline(x_turn_m * 1e12, color='#d62728', linestyle='--', linewidth=1.6,
           label=f'Classical Turning Point ($x_t = {x_turn_m*1e12:.2f}$ pm)')
ax.axhline(0, color='black', linewidth=0.9,
           label=r'Fermi Level Reference ($\mathcal{E}_F = 5.78$ eV)')

info_box = (
    f"Calculated System Parameters:\n"
    f"$Z_0 = {Z0:.2f}\\ \\Omega$ | $t_p = {tp*1e9:.2f}$ ns | $I_{{peak}} = {I_peak:.1f}$ A\n"
    f"$I_{{max}} = {I_max_mA:.2f}$ mA ($J_{{lim}} = 10^{{12}}\\ \\mathrm{{A/m^2}}$)\n"
    f"$J_{{CL,ionic}}(0) = {J_cl_ionic_0:,.2f}\\ \\mathrm{{A/m^2}}$ (Eq. S. I. 63)"
)
ax.text(0.97, 0.35, info_box, transform=ax.transAxes, fontsize=8.3,
        verticalalignment='bottom', horizontalalignment='right',
        bbox=dict(boxstyle='round,pad=0.45', facecolor='white', edgecolor='#b0bec5', alpha=0.96))

ax.set_title('Exact WKB Potential Barrier Profile in Tungsten Cathode\n' +
             r'($\phi_W = 4.5$ eV, $E_{peak} = 5.0 \times 10^{11}$ V/m)',
             fontsize=11.5, weight='bold', pad=12)
ax.set_xlabel('Distance from Cathode Surface $x$ (pm)', fontsize=10.5)
ax.set_ylabel('Barrier Energy Relative to $\\mathcal{E}_F$ (eV)', fontsize=10.5)
ax.set_xlim(0, 14)
ax.set_ylim(-0.3, 5.0)
ax.grid(True, linestyle=':', alpha=0.55)
ax.legend(loc='upper right', fontsize=8.6, framealpha=0.95)

plt.tight_layout()
plt.show()
