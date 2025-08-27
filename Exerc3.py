# def subir_escadas(n):
#     if n == 0:
#         return 1
#     if n < 0:
#         return 0
#     return subir_escadas(n - 1) + subir_escadas(n - 2)
#
# print(subir_escadas(4))

def subir_escadas_memorizacao(n, results=None):
    if results is None:
        results = {}
    if n in results:
        return results[n]
    if n == 0:
        return 1
    if n < 0:
        return 0
    results[n] = subir_escadas_memorizacao(n - 1, results) + subir_escadas_memorizacao(n - 2, results)

    # print(results)

    return results[n]

print(subir_escadas_memorizacao(4))
