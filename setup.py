from setuptools import find_packages, setup

setup(
    name="quantum-crypto-mlops",
    version="0.1.0",
    description="MLOps pipeline for quantum cryptography applications",
    author="James Englis",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "numpy>=1.21.0",
        "scipy>=1.7.0",
        "qiskit>=1.0.0",
        "qiskit-aer>=0.12.0",
        "cryptography>=3.4.0",
        "scikit-learn>=1.0.0",
        "matplotlib>=3.5.0",
        "pandas>=1.3.0",
    ],
    python_requires=">=3.8",
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov",
            "black",
            "isort",
            "flake8",
            "mypy",
            "bandit",
            "safety",
        ],
    },
)
