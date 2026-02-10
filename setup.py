from setuptools import setup, find_packages

setup(
    name="fake-python-tool",
    version="1.2.1",
    packages=find_packages(),
    install_requires=["psutil", "colorama"],
    description="A demo system utility",
    author="Dev Team",
)
