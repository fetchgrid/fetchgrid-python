from pathlib import Path
from setuptools import find_packages, setup

README = (Path(__file__).resolve().parent / "README.md").read_text(encoding="utf-8")

setup(
    name="fetchgrid",
    version="0.1.0",
    description="Zero-dependency Python SDK & CLI for FetchGrid & SocialGrid API: 58 real-time Instagram (Reels save_count, Stories, account country), LinkedIn (Proxycurl replacement), Facebook & Meta Ad Library EU reach endpoints.",
    long_description=README,
    long_description_content_type="text/markdown",
    author="FetchGrid Team",
    author_email="social@fetchgrid.cc",
    url="https://api.fetchgrid.cc/?utm_source=pypi&utm_medium=sdk&ref=pypi_pkg",
    project_urls={
        "Documentation": "https://api.fetchgrid.cc/docs?ref=pypi_docs",
        "Get Free API Key": "https://api.fetchgrid.cc/get-api-key?ref=pypi_key",
        "Prepaid Credits ($10+)": "https://api.fetchgrid.cc/prepaid?ref=pypi_prepaid",
        "SocialGrid API": "https://socialgridapi.social/?ref=pypi_socialgrid",
    },
    license="MIT",
    python_requires=">=3.9",
    packages=find_packages(),
    entry_points={"console_scripts": ["fetchgrid=fetchgrid:main"]},
    keywords=[
        "instagram-api",
        "linkedin-api",
        "proxycurl-alternative",
        "meta-ad-library",
        "facebook-api",
        "social-media-api",
        "mcp",
        "ai-agents",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
