from setuptools import setup, find_packages

setup(
    name='ep_lib',
    version='0.1',
    packages=find_packages(),
    install_requires=[
        "cryptography==44.0.2",
        "flask-restx==1.3.2",
        "inject==5.0.0",
        "python-dotenv==0.21.1",
        "PyJWT==2.9.0",
        "loguru==0.6.0",
        "pandas==1.5.3",
        "numpy==1.23.5",
        "minio==7.2.7",
        "Flask-Bcrypt==1.0.1",
        "requests==2.32.3",
        "itsdangerous==2.2.0",
        "gunicorn==24.1.1",
        "Werkzeug==3.1.5",
        "Jinja2==3.1.6",
        "MarkupSafe==2.1.5",
        "Flask-PyMongo==2.3.0",
        "pymongo==4.20.2",
        "Flask-Cors==6.0.2"
    ],
    author='Berexia dev',
    author_email='berexiadev@berexia.com',
    description='SMIT E-PRDUITS library',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.11',
)
