from setuptools import setup, find_packages
import os

setup(
    name="DAB_PROJECT",
    version="0.1.0",
    author="Vijay Shanker",
    author_email="deontics@gmail.com",
    packages=find_packages("./src"),
    package_dir={"": "./src"},
    install_requires=["setuptools"],
    entry_points={"packages": ["main=dab_project.main:main"]},
)
