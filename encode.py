def encode_message(S, N):
    S = list(S)
    for i in range(0, N - 1, 2):
        S[i], S[i + 1] = S[i + 1], S[i]
    for i in range(N):
        S[i] = chr(ord('z') - (ord(S[i]) - ord('a')))
    print("".join(S))

T = int(input())
for _ in range(T):
    N = int(input())
    S = input().strip()
    encode_message(S, N)
