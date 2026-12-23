from functools import reduce

try:
    import hashlib
except ImportError:
    hashlib = None

MASK32 = 0xFFFFFFFF

def rotl32(value, shift):
    # циклический сдвиг 32-битного числа влево.
    left = value << shift
    right = value >> (32 - shift)
    result = left | right
    return result & MASK32

def padding(message):
    # ддополнение сообщения до блоков по 512 бит
    data = 0
    # перевод символов в числа
    for ch in message:
        data = (data << 8) | ord(ch)
    # длина исходного сообщения в битах
    message_length = len(message) * 8

    # добавление единичного бита
    data = (data << 1) | 1

    # считаем количество нулей
    total_bits = len(message) * 8 + 1
    zero_bits = (448 - total_bits) % 512

    # добавление нулей
    data = data << zero_bits

    # добавление длины сообщения
    data = (data << 64) | message_length

    # количество блоков по 512 бит
    total_length = total_bits + zero_bits + 64
    num_blocks = total_length // 512

    # разделение данных на блоки
    mask512 = (1 << 512) - 1

    for block_idx in range(num_blocks - 1, -1, -1):
        block = (data >> (block_idx * 512)) & mask512
        yield block

def genW(x):
    # создание 80 раундовых слов.
    W = [0] * 80
    for i in range(80):
        if i < 16:
            W[i] = (x >> (32 * (15 - i))) & MASK32
        else:
            value = W[i - 3] ^ W[i - 8] ^ W[i - 14] ^ W[i - 16]
            W[i] = rotl32(value, 1)

    def makeGenerator(j):
        return W[j]

    return makeGenerator


def sha1(message):
    # начальные значения SHA-1
    H = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]

    # обрабатывание блоков сообщения
    for x in padding(message):
        W = genW(x)
        # создание пяти рабочих переменных
        A, B, C, D, E = H
        # выполнение 80 раундов
        for j in range(80):
            if j < 20:
                f = (B & C) | ((~B & MASK32) & D)
                K = 0x5A827999
            elif j < 40:
                f = B ^ C ^ D
                K = 0x6ED9EBA1
            elif j < 60:
                f = (B & C) | (B & D) | (C & D)
                K = 0x8F1BBCDC
            else:
                f = B ^ C ^ D
                K = 0xCA62C1D6

            # вычисление нового значения
            temp = (rotl32(A, 5) + f + E + K + W(j)) & MASK32

            # перемещение значения
            E = D
            D = C
            C = rotl32(B, 30)
            B = A
            A = temp

        # обновление пяти значений H
        H[0] = (H[0] + A) & MASK32
        H[1] = (H[1] + B) & MASK32
        H[2] = (H[2] + C) & MASK32
        H[3] = (H[3] + D) & MASK32
        H[4] = (H[4] + E) & MASK32

    return makeHashStr(H)


def makeHashStr(H):
    # преобразование результата в HEX-строку
    res = hex(reduce(lambda a, b: (a << 32) | b, H, 0))[2:]
    return res if len(res) == 40 else "0" * (40 - len(res)) + res

if __name__ == "__main__":

    # контрольные тесты
    tests = [
        ("", "da39a3ee5e6b4b0d3255bfef95601890afd80709"),
        ("abc", "a9993e364706816aba3e25717850c26c9cd0d89d"),
        ("a" * 55, "c1c8bbdc22796e28c0e15163d20899b65621d65a"),
        ("a" * 56, "c2db330f6083854c99d4b5bfb6e8f29f201be699"),
        ("a" * 64, "0098ba824b5c16427bd7a1122a5a442a25ec644d"),
        (
            "abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq",
            "84983e441c3bd26ebaae4aa1f95129e5e54670f1",
        ),
        (
            "The quick brown fox jumps over the lazy dog",
            "2fd4e1c67a2d28fced849ee1bb76e7391b93eb12",
        ),
        (
            "The quick brown fox jumps over the lazy cog",
            "de9f2c7fd25e1b3afad3e85a0bd17d9b100db4b3",
        ),
    ]

    # проверяем все тесты
    for msg, ref_hex in tests:

        expected = (
            hashlib.sha1(msg.encode("ascii")).hexdigest()
            if hashlib is not None
            else ref_hex
        )

        actual = sha1(msg)

        status = "OK" if actual == expected else "FAIL"

        label = msg if len(msg) <= 24 else msg[:21] + "... (len=" + str(len(msg)) + ")"

        print("[{}] {:32} -> {}".format(status, label, actual))

        assert actual == expected, "Не совпало для {!r}: {} != {}".format(
            msg, actual, expected
        )

    print("\nВсе 8 тестов пройдены! Ваша реализация SHA-1 работает точно по стандарту.")

    # проверяем лавинный эффект
    h_dog = sha1("The quick brown fox jumps over the lazy dog")
    h_cog = sha1("The quick brown fox jumps over the lazy cog")

    diff_bits = bin(int(h_dog, 16) ^ int(h_cog, 16)).count("1")

    print("\nЛавинный эффект (dog vs cog, разница 1 символ):")
    print("  dog ->", h_dog)
    print("  cog ->", h_cog)
    print("  Изменилось бит: {} из 160 ({:.1f}%)".format(
        diff_bits, diff_bits / 160.0 * 100.0
    ))
