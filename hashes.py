import hashlib
import hmac

key = b"demo-key"
for message in (b"Hello", b"hello"):
    digest = hashlib.sha256(message).hexdigest()
    mac = hmac.new(key, message, hashlib.sha256).hexdigest()
    print(message.decode())
    print("SHA-256:", digest)
    print("HMAC:   ", mac)

original = hmac.new(key, b"Hello", hashlib.sha256).digest()
changed = hmac.new(key, b"hello", hashlib.sha256).digest()
print("Original verified:", hmac.compare_digest(original, hmac.new(key, b"Hello", hashlib.sha256).digest()))
print("Changed verified:", hmac.compare_digest(original, changed))
