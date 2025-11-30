import os, json

def save_segments_info(segments_versions, json_path):
    """Enregistre les infos des segments dans un JSON"""
    with open(json_path, "w") as f:
        json.dump(segments_versions, f, indent=4)

def get_segments_info(json_path, segments_folder):
    """Récupère la liste des segments existants"""
    if not os.path.exists(json_path):
        return {"ready": False}

    with open(json_path, "r") as f:
        data = json.load(f)

    existing_segments = [
        seg["name"] if os.path.exists(os.path.join(segments_folder, seg["name"])) else None
        for seg in data
    ]
    return {"ready": True, "segments": existing_segments}
