import base64
import os
from cryptography.hazmat.primitives import cmac
from cryptography.hazmat.primitives.ciphers import algorithms
from cryptography.exceptions import InvalidSignature

#1. CMAC 생성 (송신자)
key = os.urandom(16)
message = 'Message, 메시지인증코드테스트'
c = cmac.CMAC(algorithms.AES(key))
c.update(message.encode('utf-8'))
signature = c.finalize()
print('key(base64): ', base64.b64encode(key).decode())
print('key(hex): ', key.hex())
print('Message: ', message)
print('Signature: ', signature.hex())

# 송신자->수신자 (message, signature) 전송

# CMAC 검증 (수신자)
key1 = key  # 송신자와 동일한 키 사용
try:
    c2 = cmac.CMAC(algorithms.AES(key1))
    c2.update(message.encode('utf-8'))
    c2.verify(signature)
    print("CMAC 검증 성공: 메세지가 위변조 되지 않았습니다.")
except InvalidSignature:
    print("CMAC 검증 실패: 메세지가 위변조 되었습니다.")