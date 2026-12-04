from pathlib import Path
from setuptools import find_packages, setup

readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="datacleankitdraft",
    version="0.1.0",
    description="An OOP Python library for structured data cleaning and validation.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Group Name",
    author_email="your-group@example.com",
    url="https://github.com/your-org/datacleankitdraft",
    packages=find_packages(exclude=("tests",)),
    python_requires=">=3.9",
    install_requires=[],
    extras_require={
        "pandas": ["pandas>=1.5.0"],
        "dev": ["pytest>=7.0.0", "build", "twine"],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)
