# Exact WKB Potential Barrier Profile & Quantum Tunneling Transmission

This component implements the numerical integration of the **Wentzel–Kramers–Brillouin (WKB) potential barrier** and evaluates the **quantum tunneling transmission probability** ($P_{\text{WKB}}$) for electrons at the Fermi level ($`\mathcal{E}_F = 5.78\ \text{eV}`$) of a tungsten cathode ($\phi_W = 4.5\ \text{eV}$) under an extreme apex electric field ($E_{\text{peak}} = 5.0 \times 10^{11}\ \text{V/m}$). It bridges picometer-scale quantum barrier penetration with macroscopic UHV discharge parameters.

## 📊 Visual Output

The script renders a picometer-scale spatial potential energy profile from $x = 0$ to $14\ \text{pm}$:

* **Triangular Potential Barrier $V(x)$:** Plots the linear barrier decay $V(x) = \phi_W - e E_{\text{peak}} x$ relative to the Fermi level reference.
* **WKB Tunneling Region & Turning Point:** Shades the classically forbidden tunneling zone up to the classical turning point $x_t = 9.00\ \text{pm}$, displaying an exact WKB transmission probability of $P_{\text{WKB}} = 87.77\%$.
* **Coupled System Summary Box:** Embeds key derived system parameters directly on the plot, including characteristic impedance ($Z_0 = 141.42\ \Omega$), RLC current peak ($I_{\text{peak}} = 334.9\ \text{A}$ at $t_p = 21.73\ \text{ns}$), Fowler-Nordheim trigger current ($I_{\max} = 62.83\ \text{mA}$), and initial ionic Child-Langmuir density ($J_{\text{CL},\text{ionic}}(0) = 16,934.89\ \text{A/m}^2$).

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Solves the exact WKB transmission integral via adaptive quadrature (`scipy.integrate.quad`) with classical turning point $x_t = \phi_W / E_{\text{peak}}$:

$$P_{\text{WKB}} = \exp\left(-2 \int_0^{x_t} \frac{\sqrt{2 m_e (\phi_W - e E_{\text{peak}} x)}}{\hbar}\, dx\right)$$

* **Core Dependencies:** `numpy`, `scipy`, `matplotlib`.
* **Execution Paradigm:** Computes exact adaptive quadrature over the triangular barrier, evaluates coupled circuit/emission metrics, and renders a 300 DPI annotated figure.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy scipy matplotlib
   ```
2. Run the computational script:
   ```bash
   python wkb_barrier_and_fowler_nordheim.py
   ``` 

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
