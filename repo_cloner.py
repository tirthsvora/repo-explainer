import pandas as pd
from git import Repo

def clone_repo(repo_url):
    try:
        repo = Repo.clone_from(repo_url, 'cloned_repo')

    except:
        print("Failed cloning the repo")
        return None

url = input("Please enter the GitHub Repository URL: ")
repo_object = clone_repo(url)   


