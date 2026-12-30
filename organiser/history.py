from organiser.files import path, exists
from organiser.utils import generate_uuid4
import json

history_file_path = path(__file__).parent / 'logs' / 'history.json'

class History:
    def __init__(self, data):
        self.history_data : dict = data or {}
        self.current = None

    def get_history(self, history_id, update_current=True, default=[]):
        if update_current:
            self.current = history_id
        if not self.history_data.get(history_id):
            self.history_data[history_id] = default
        
        return self.history_data.get(history_id)

class HistoryManager:
    def __init__(self):
        history_config = configure_history()
        self.name = history_config["name"]
        self.version = history_config["version"]
        self.last_id = history_config["last_id"]
        self.history = History(history_config["history"])

    def commit(self):

        commit_data = {
            "name" : self.name,
            "version" : self.version,
            "last_id" : self.history.current,
            "history" : self.history.history_data
        }

        with open(history_file_path, "w") as file:
            json.dump(commit_data, file, indent=4)
        

    def set_last_id(self, id):
        self.last_id = id

    


def configure_history():

    history_file_path.parent.mkdir(exist_ok=True)
    if not exists(history_file_path):
        with open(history_file_path, "w") as file:
            
            default_config = {
                "name" : "history file",
                "version" : 1,
                "last_id" : generate_uuid4(),
                "history" : {}
            }

            json.dump(default_config, file, indent=4)
            return default_config

    else:
        with open(history_file_path) as file:
            config = json.load(file)
            return config

history_manager = HistoryManager()