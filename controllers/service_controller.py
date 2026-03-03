from models.record_model import create_record
from utils.io_utils import load_data, save_data

DB_PATH = "data/database.json"

def list_maintenance():
    return load_data(DB_PATH) 

def register_maintenance(plate, model, date, description):
    data = load_data(DB_PATH)
    new = create_record(plate, model, date, description)
    data.append(new)
    save_data(DB_PATH, data)

def update_maintenance(index, new_model=None, new_date=None, new_description=None):
    data = load_data(DB_PATH)
    if 0 <= index < len(data):
        if new_model:
            data[index]["model"] = new_model
        if new_date:
            data[index]["date"] = new_date
        if new_description:
            data[index]["description"] = new_description
        save_data(DB_PATH, data)
        return True
    return False

def remove_maintenance(index):
    data = load_data(DB_PATH)
    if 0 <= index < len(data):
        data.pop(index)
        save_data(DB_PATH, data)
        return True
    return False