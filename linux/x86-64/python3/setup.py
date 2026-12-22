#!/usr/bin/env python

from setuptools import setup, find_packages

setup(
    name="pyacrcloud",
    version="1.0.13",
    packages=find_packages(),
    install_requires=['requests'],

    package_data={
        '': ['*.txt', '*.rst'],
        'acrcloud': ['*.so'],
    },

    author="ACRCloud",
    author_email="support@acrcloud.com",
    description='Python wrapper for acrcloud libraries',
    license='MIT',
    keywords="ACRCLoud Python SDK",
    platforms=['macos'],
    url='https://github.com/acrcloud/acrcloud_sdk_python',
    zip_safe=False,
    #options={
    #    'bdist_wheel': {
    #        'plat-name': 'macosx_11_0_arm64'
    #    }
    #}
    # could also include long_description, download_url, classifiers, etc.
)
