from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT = "-e ."

def get_requirements(file_path: str) -> List[str]:
    """
    This function returns the list of requirements
    """

    requirements = []

    with open(file_path) as file_obj:
        requirements = file_obj.readlines()

        # Remove newline characters and extra spaces
        requirements = [req.strip() for req in requirements]

        # Remove -e . safely (even if spaces exist)
        requirements = [req for req in requirements if req.replace(" ", "") != "-e."]

    return requirements


setup(
    name="mlproject",
    version="0.0.1",
    author="Yash Chavan",   # optional but recommended
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)