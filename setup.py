from setuptools import setup, find_packages


setup(
    name="qasmx",

    version="0.1",

    packages=find_packages(),

    py_modules=[
        "cli"
    ],

    entry_points={
        "console_scripts":[
            "qasmx=cli:main"
        ]
    }
)