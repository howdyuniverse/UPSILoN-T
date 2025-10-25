from setuptools import find_packages, setup


setup(
    name='upsilont',
    version='0.1.0',
    description='UPSILoN-T',
    long_description='',
    platforms=['any'],
    packages=find_packages(),
    include_package_data=True,
    url='https://github.com/dwkim78/UPSILoN-T',
    license='Apache v2.0',
    author='Dae-Won Kim',
    author_email='dwk@etri.re.kr',
    install_requires=['scikit-learn==1.6.1', 'numpy==2.0.2',
                      'scipy==1.16.2', 'pandas==2.2.2'],
    keywords=['Machine Learning', 'Periodic Variable Stars', 'Time Series'],
    classifiers=[
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3.5',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
    ]
)
