"""
two_sum.py

Función para listas ordenadas: devuelve el par (a, b) tal que a + b == target.
Si no existe, devuelve None.

Complejidad: O(n) tiempo, O(1) espacio adicional. Escala a 1_000_000 elementos.
"""

from typing import List, Optional, Tuple

def two_sum_sorted(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
    """
    Dado `nums` ordenado ascendentemente y un entero `target`,
    retorna el primer par (a, b) (con a <= b) tal que a + b == target.
    Si hay múltiples pares, devuelve el primero encontrado por el barrido dos-punteros.
    Si no hay, devuelve None.

    Suposiciones:
    - `nums` está en orden ascendente.
    - Los elementos son enteros.
    - Se prioriza eficiencia (uso de dos punteros).
    """
    i = 0
    j = len(nums) - 1

    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return (nums[i], nums[j])
        if s < target:
            i += 1
        else:
            j -= 1
    return None

# Helper: versión que devuelve índices (en caso de que se necesiten)
def two_sum_sorted_indices(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
    i = 0
    j = len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return (i, j)
        if s < target:
            i += 1
        else:
            j -= 1
    return None
