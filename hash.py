# import hashlib

# def get_file_id(file_path):
#     """Generate unique hash for entire file content"""
#     with open(file_path, "rb") as f:
#         file_bytes = f.read()
#     return hashlib.sha256(file_bytes).hexdigest()
import hashlib

def get_file_id(file_path):
    """Generate a unique hash (MD5) for the given file."""
    hasher = hashlib.md5()
    with open(file_path, "rb") as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()