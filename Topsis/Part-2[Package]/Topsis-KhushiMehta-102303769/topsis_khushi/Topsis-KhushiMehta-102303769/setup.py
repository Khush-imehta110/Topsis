from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="Topsis-KhushiMehta-102303769",
    version="1.0.1",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "openpyxl"
    ],
    entry_points={
        "console_scripts": [
            "topsis=topsis_khushi.topsis:main"
        ]
    },
    author="Khushi Mehta",
    description="Command-line implementation of TOPSIS decision making method",
    long_description=long_description,
    long_description_content_type="text/markdown",
)
