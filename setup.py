from setuptools import setup, find_packages

setup(
    name="PySignal",
    version="0.1.0",
    description="Python toolkit for time-frequency signal processing and gravity anomaly interpretation",
    author="Naeim Mousavi",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "pandas",
        "scipy",
        "matplotlib"
    ],
)