"""Setup script for omie-data package."""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="omie-market-data",
    version="0.1.0",
    author="Valter Caldeira",
    author_email="valterjpcaldeira.developer@gmail.com",
    description="Python library to fetch electricity market data from OMIE",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/valterjpcaldeira/omie-data",
    packages=find_packages(),
    license="MIT",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
    python_requires=">=3.7",
    install_requires=[
        "pandas>=1.3.0",
    ],
    keywords=["omie", "electricity", "market", "spain", "iberian", "energy"],
    project_urls={
        "Source": "https://github.com/valterjpcaldeira/omie-data",
        "Issues": "https://github.com/valterjpcaldeira/omie-data/issues",
    },
)
