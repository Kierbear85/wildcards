from pathlib import Path

file = Path("/home/kieran/docker/character-generator/wildcards/components/Pose/pose.txt")
file.write_text(file.read_text(encoding="utf-8").lower(), encoding="utf-8")