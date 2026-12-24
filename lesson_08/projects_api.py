import requests


class YougileProjectsApi:
    def __init__(self, url, token) -> None:
        self.url = url
        self.token = token

    def create_project(self, title):
        my_headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + self.token
        }
        project = {
            "title": title
        }
        resp = requests.post(self.url + 'api-v2/projects',
                             json=project, headers=my_headers)
        return resp

    def update_project(self, new_title, id):
        my_headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + self.token
        }
        new_project = {
            "title": new_title
        }
        resp = requests.put(self.url + f'api-v2/projects/{id}',
                            json=new_project, headers=my_headers)
        return resp

    def get_project_id(self, id):
        my_headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + self.token
        }
        resp = requests.get(self.url + f'api-v2/projects/{id}',
                            headers=my_headers)
        return resp
