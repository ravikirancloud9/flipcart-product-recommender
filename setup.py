from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Flipcart-recommender",
    version="0.1",
    description="A product recommendation system for Flipcart",
    author="Ravi Kiran",
    packages=find_packages(),
    install_requires=requirements
)