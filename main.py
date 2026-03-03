import hashlib


message = "Blockchain"


message_bytes = message.encode()


hash_object = hashlib.sha256(message_bytes)

hash_result = hash_object.hexdigest()


print("SHA-256 Hash:", hash_result)
