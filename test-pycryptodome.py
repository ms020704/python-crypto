from Crypto.Hash import SHA256

hash_object = SHA256.new(data=b"FirstSecondThird")
# hash object.update(b"Second")
# hash object.update(b"Third")
print(hash_object.digest())
print(hash_object.hexdigest())
