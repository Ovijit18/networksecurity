from setuptools import setup, find_packages
from typing import List

def get_requirements() -> List[str]:
    requirement_lst: List[str]= []
    try:
        with open('requirements.txt') as file:
            # Read lines from the files
            lines = file.readlines()
            ## Process each line
            for line in lines:
                requirement = line.strip()
                ## ignore the empty lines and comments
                if requirement and requirement != '-e .':
                    requirement_lst.append(requirement)

    except FileNotFoundError:
        print("requirements.txt file not found.")

    return requirement_lst

print(get_requirements())


setup(
    name='NetworkSecurity',
    version='0.0.1',
    author='Ovijit Shinha',
    author_email='ovijit.shinha@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements(),
)