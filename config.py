import json


class Config:
    def __init__(self, config_dict=None):
        self._config = config_dict or {}

    def get(self, key, default=None):
        keys = key.split(".")
        value = self._config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        return value if value is not None else default

    def set(self, key, value):
        keys = key.split(".")
        config = self._config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value

    def load(self, file_path):
        with open(file_path, "r") as f:
            self._config = json.load(f)

    def save(self, file_path):
        with open(file_path, "w") as f:
            json.dump(self._config, f, indent=2)
