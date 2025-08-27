# def subir_escadas(n):
#     if n == 0:
#         return 1
#     if n < 0:
#         return 0
#     return subir_escadas(n - 1) + subir_escadas(n - 2)
#
# print(subir_escadas(4))


def subir_escadas_iterativa(n):
    if n < 0:
        return 0
    if n == 0 or n == 1:
        return 1

    anterior = 1
    ret = 1
    while (n > 1):
        prox = ret + anterior
        anterior = ret
        ret = prox

        n -= 1

    return ret

print(subir_escadas_iterativa(4))
