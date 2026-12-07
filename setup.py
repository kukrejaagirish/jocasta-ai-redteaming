from setuptools import setup, find_packages

setup(
    name="jocasta-ai-redteaming",
    version="1.0.0",
    author="Mr. Girish Ramesh Kukreja",
    author_email="kukrejaagirish@gmail.com",
    description="Enterprise Autonomous LLM Red Teaming, Prompt Injection Firewall & RAG Poisoning Defense Engine",
    packages=find_packages(),
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "jocasta=jocasta.cli:main",
        ],
    },
)
