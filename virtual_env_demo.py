# ----------------------------
# VIRTUAL ENVIRONMENTS
# ----------------------------

'''
# Create a virtual environment
python -m venv env

# Activate the environment
env\bin\activate.bat     # Windows CMD
# OR
env\Scripts\activate     # Windows PowerShell

# Install packages
pip install requests==2.9.*

# Run your script
python test.py

# Deactivate the environment
deactivate
'''


# ----------------------------
# PIPENV
# ----------------------------

'''
# Install pipenv
pip install pipenv

# Create environment using Pipfile
pipenv install

# Install packages ignoring Pipfile requirements
pipenv install --ignore-pipfile

# Show the virtual environment path
pipenv --venv

# Activate the pipenv shell
pipenv shell

# Install a package
pipenv install requests

# Show outdated packages
pipenv update --outdated

# Update a specific package
pipenv update requests

# Uninstall a package
pipenv uninstall requests

# Show dependency graph
pipenv graph

# Run your script
python test.py

# Exit the shell
exit
'''


# ----------------------------
# PUBLISH PACKAGES
# ----------------------------

'''
pip install setuptools wheel twine
'''