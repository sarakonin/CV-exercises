# fix files paths and filter for specific deployments

import json
import re
import paths
from pathlib import Path

from scripts.paths import raw_data_dir, metadata_dir

my_deps = ['Cell221Camera2', 'Cell221Camera4', 'Cell37Camera4K', 'Cell47Camera3', 'Cell57Camera2']

f = open("/home/s/projects/cv-practice/data/metadata/wsu-lynx.json")
data = json.load(f)

images_by_id = {img["id"]: img for img in data["images"]}

filtered_img = []
filtered_ids = set()

# print(images_by_id)

# print(data["images"][0])
# # {'location': 'Lynx2016_2017_RawCameraData/Cell100Camera1', 'file_name': 'Lynx2016_2017_RawCameraData/Cell100Camera1/IMG_0001 (3).JPG', 'id': 'Lynx2016_2017_RawCameraData/Cell100Camera1/IMG_0001 (3).JPG', 'datetime': '2016-07-04T16:45:13', 'seq_id': 'location_Lynx2016_2017_RawCameraData/Cell100Camera1_sequence_index_02499', 'seq_num_frames': 4, 'frame_num': 3}
# print(data["images"][0].keys())
# # dict_keys(['location', 'file_name', 'id', 'datetime', 'seq_id', 'seq_num_frames', 'frame_num'])
# print(data["images"][0]["file_name"])
# # Lynx2016_2017_RawCameraData/Cell100Camera1/IMG_0001 (3).JPG
# print(data["images"][0]["location"])
# # Lynx2016_2017_RawCameraData/Cell100Camera1
# print(data["images"][0]["id"])
# # Lynx2016_2017_RawCameraData/Cell100Camera1/IMG_0001 (3).JPG
# print(data["annotations"][0])

for img in data["images"]:
    dep = re.search(".*/(.*)", img["location"]).group(1)
    if dep in my_deps:
        img["location"] = str(raw_data_dir / dep)
        img["file_name"] = str(raw_data_dir / dep / Path(img["file_name"]).name)
        # img["id"]=str(raw_data_dir / dep / Path(img["file_name"]).name)
        filtered_img.append(img)
        filtered_ids.add(img["id"])

filtered_ann = [i for i in data["annotations"] if i["image_id"] in filtered_ids]

output = {**data, "images": filtered_img, "annotations": filtered_ann}
with open(metadata_dir / "filtered-wsu-lynx.json", "w", encoding="UTF-8") as f:
    json.dump(output, f, indent=2)

f.close()
