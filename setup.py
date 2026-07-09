# from setuptools import setup, find_packages

# setup(
#     name="microsoft_sso",
#     version="1.0.0",
#     packages=find_packages(),
#     install_requires=["msal", "requests"],
#     author="Your Name",
#     description="Simple Microsoft SSO Library",
#     python_requires=">=3.8",
# )

from setuptools import setup, find_packages

setup(
    name="microsoft-sso",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@company.com",
    description="Simple Microsoft SSO (Azure AD / Entra ID) library for Python",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/richareddy03/microsoft-sso",  # Update after creating repo
    packages=find_packages(),
    install_requires=[
        "msal>=1.28.0",
        "requests>=2.32.0"
    ],
    python_requires=">=3.8",
    keywords=["sso", "microsoft", "azure", "entra", "login"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)