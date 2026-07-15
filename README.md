# PySignal

## A Python Toolkit for Time-Frequency Signal Processing and Spectral Analysis

PySignal is an open-source Python toolkit for time-frequency signal analysis, spectral processing, and physics-informed signal interpretation.

The project provides a modular implementation of modern signal processing techniques, including the Hilbert Transform, Hyperbolic S-Transform (HST), spectral analysis, synthetic signal generation, and visualization utilities.

Although the current release demonstrates these methods using gravity anomaly interpretation, the framework is designed to be easily extended to other domains such as seismic exploration, biomedical signals (ECG/EEG), vibration monitoring, acoustics, radar, and general scientific time-series analysis.

---

# Features

* Time-frequency signal analysis
* Hyperbolic S-Transform (HST)
* Analytic signal extraction (Hilbert Transform)
* Spectral decomposition and visualization
* Synthetic signal generation
* Physics-informed inversion workflows
* 2D and 3D visualization
* Noise simulation for synthetic experiments
* Modular Python implementation
* Research-oriented examples

---

# Current Example Application

The current implementation demonstrates a complete workflow for gravity anomaly interpretation.

The example includes:

* Synthetic gravity anomaly generation
* Analytic signal computation
* Hyperbolic S-Transform analysis
* Spectral feature extraction
* Physics-informed depth estimation
* Visualization of intermediate and final results

This example reproduces and modernizes the methodology proposed in the publications listed below.

---

# Workflow

```
Synthetic Signal
        │
        ▼
Signal Preprocessing
        │
        ▼
Hilbert Transform
        │
        ▼
Hyperbolic S-Transform
        │
        ▼
Time-Frequency Analysis
        │
        ▼
Spectral Feature Extraction
        │
        ▼
Physics-Based Interpretation
        │
        ▼
Final Estimation
```

---

# Repository Structure

```
PySignal/

├── signal_generator.py          # Synthetic signal generation
├── signal_analysis.py           # Time-frequency analysis pipeline
├── gravity.csv                  # Example dataset
├── plots/
│   ├── gravity.png
│   ├── analytic_signal.png
│   ├── hst_2d.png
│   ├── hst_3d.png
│   └── depth_estimation.png
├── README.md
└── LICENSE
```

---

# Installation

## Requirements

* Python 3.10+
* NumPy
* SciPy
* Pandas
* Matplotlib

Install dependencies

```bash
pip install numpy scipy pandas matplotlib
```

---

# Usage

## Generate a synthetic example

```bash
python signal_generator.py
```

This generates

* Synthetic signal
* Example dataset
* Initial visualization

---

## Run time-frequency analysis

```bash
python signal_analysis.py
```

Outputs include

* Signal visualization
* Analytic signal
* Time-frequency spectrum
* HST scalogram
* 3D spectral surface
* Estimated depth profile (gravity example)

---

# Current Signal Processing Components

The current version includes

* Synthetic signal generation
* Hilbert Transform
* Hyperbolic S-Transform
* Spectral analysis
* Time-frequency representation
* Physics-informed inversion
* Data visualization

Future versions are planned to include

* Short-Time Fourier Transform (STFT)
* Continuous Wavelet Transform (CWT)
* FFT utilities
* Feature extraction
* Denoising algorithms
* Signal filtering
* Machine Learning utilities for signal analysis

---

# Example Outputs

* Synthetic signal
* Time-frequency map
* Analytic signal envelope
* HST spectrum
* 3D spectral visualization
* Estimated physical parameters

---

# Applications

PySignal is designed as a general signal processing framework and can be applied to

* Time-frequency analysis
* Spectral signal processing
* Geophysical signal interpretation
* Seismic data analysis
* Biomedical signal processing (ECG, EEG)
* Acoustic signal analysis
* Structural health monitoring
* Vibration analysis
* Research and education
* Scientific computing

---

# Citation

If you use the gravity interpretation example in academic work, please cite

Mousavi, N., & Ardestani, V. E. (2016). *Application of Hyperbolic S-transform in Environmental Gravity Investigation.* Journal of Environmental and Engineering Geophysics, 21(2), 47–56.

https://doi.org/10.2113/JEEG21.2.47

Mousavi, N., & Ardestani, V. E. (2016). *Depth estimation of gravity anomalies by S-transform of analytic signal.* Journal of the Earth and Space Physics, 41(4), 115–124.

https://doi.org/10.22059/jesphys.2015.57228

---

# License

This project is released under the MIT License.

See the LICENSE file for details.
