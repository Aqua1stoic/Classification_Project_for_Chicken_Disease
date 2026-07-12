import setuptools

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

__version__ = "0.0.0"

REPO_NAME = "Classification_Project_for_Chicken_Disease"
AUTHOR_USER_NAME = "Aqua1stoic"
SRC_REPO = "CNN_Classifier_for_Chicken_disease"
AUTHOR_EMAIL = "aquaintuition@gmail.com"


setuptools.setup(
    name=SRC_REPO,
    version=__version__,
    author=AUTHOR_USER_NAME,
    author_email=AUTHOR_EMAIL,
    description= "a small python package for CNN app",
    long_description= long_description,
    long_description_content= "text/markdown",
    url= f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}",
    project_urls= "Bug Tracker" : f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}",
    package_dir= {"": "src"},
    packages= setuptools.find_packages(where= "src")
)