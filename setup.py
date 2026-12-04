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
    author="DataCleanKitDraft Team",
    url="[https://github.com/lynx-182007/DataCleanKitDraft](https://github.com/lynx-182007/DataCleanKitDraft)",
    packages=find_packages(exclude=("tests",)),
    python_requires=">=3.9",
    install_requires=[],
)
