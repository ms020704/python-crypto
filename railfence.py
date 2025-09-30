'''
Rail Fence Cipher 원리 정리

키값 = 레일(줄)의 개수

평문을 위아래로 지그재그로 써 내려간 후, 줄 단위로 읽으면 암호문이 됨.

복호화는 암호문을 다시 지그재그 형태로 채워 평문을 복원.

예시 (키=3, 평문=HELLOCRYPTO):

H   L   C   P
E L O R Y T
L   O   T
암호문 = HLCP E LORYT LOT → HLCPELORYTLOT
'''

def railfence_encrypt(text, key):
    # key = 레일 수
    fence = [['' for _ in range(len(text))] for _ in range(key)]
    row, direction = 0, 1
    for col, char in enumerate(text):
        fence[row][col] = char
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction
    encrypted = ''.join(''.join(r) for r in fence)
    return encrypted

def railfence_decrypt(cipher, key):
    fence = [['' for _ in range(len(cipher))] for _ in range(key)]
    row, direction = 0, 1
    positions = []
    for col in range(len(cipher)):
        positions.append((row, col))
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction
    idx = 0
    for r, c in positions:
        fence[r][c] = cipher[idx]
        idx += 1
    row, direction = 0, 1
    result = ''
    for col in range(len(cipher)):
        result += fence[row][col]
        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1
        row += direction
    return result

if __name__ == "__main__":
    plain = "HELLOCRYPTO"
    key = 3
    cipher = railfence_encrypt(plain, key)
    print("평문 :", plain)
    print("암호문 :", cipher)
    decrypted = railfence_decrypt(cipher, key)
    print("복호문 :", decrypted)
