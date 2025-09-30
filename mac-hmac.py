from cryptography.hazmat.primitives import hashes, hmac
from cryptography.exceptions import InvalidSignature

#1. HMAC 생성 (송신자)
key = 'supersecretkey'.encode('utf-8')
message = 'message authentication code test. 메세지 인증코드 테스트'
h = hmac.HMAC(key, hashes.SHA256())
h.update(message.encode('utf-8'))
signature = h.finalize()

print('key: ', key)
print('message: ', message)
print('HMAC: ', signature.hex())

#2. HMAC 검증 (수신자)
key = 'supersecretkey'.encode('utf-8')
message = 'message authentication code test. 메세지 인증코드 테스트1'
try:
    h2 = hmac.HMAC(key, hashes.SHA256())
    h2.update(message.encode('utf-8'))
    h2.verify(signature)
    print("HMAC 검증 성공: 메세지가 위변조 되지 않았습니다.")
except InvalidSignature:
    print("HMAC 검증 실패: 메세지가 위변조 되었습니다.")