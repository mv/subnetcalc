
from setuptools import setup
from setuptools import find_packages


description='Subnetcalc: A command line utility to calculate VPC subnets organized in layers of different sizes.',

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name='subnetcalc',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},

    version='0.2.0',

    scripts=[
        'bin/subnetcalc',
    ],

    url='https://github.com/pismo/pismo-subnetcalc',
    author='Mv/Marcus Ferreira',
    author_email='marcus.ferreira@pismo.io',

    license='Private',
    description=description,
    long_description=long_description,
    long_description_content_type="text/markdown",

    install_requires=[
       '',
    ],

    python_requires='>=3.11',
    classifiers=[
        "License :: Private :: Copyright by Pismo. All rights reserved.",
#       "License :: OSI Approved :: MIT License",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        'Programming Language :: Python :: 3.11'
    ],

)
