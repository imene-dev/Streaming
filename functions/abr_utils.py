import os, json

def choose_resolution(json_path, bandwidth):
    """Retourne la résolution adaptée selon la bande passante"""
    if not os.path.exists(json_path):
        return {"ready": False}

    with open(json_path, "r") as f:
        data = json.load(f)

    if bandwidth < 800: res = "360p"
    elif bandwidth < 1500: res = "480p"
    elif bandwidth < 3500: res = "720p"
    elif bandwidth < 8000: res = "1080p"
    else: res = "4k"

    segments_links = [seg["versions"][res] for seg in data]
    return {"resolution": res, "segments": segments_links, "ready": True}
