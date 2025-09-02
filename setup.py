from setuptools import find_packages,setup
from typing import List
HYPHEN_E_DOT='-e .'
# ...existing code...
def get_requirements(file_path:str)->List[str]:
# ...existing code...
    '''This Function Will retuen the lost of requirements'''
    requirements=[]
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements=[req.replace('\n',"") for req in requirements]
        
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
    return requirements
            



setup(
    name="ML Project",
    version="0.0.1",
    author="Krishna Mittal",
    author_email="krishnamittal403@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)