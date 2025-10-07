# Notas de diseño / rendimiento

* Usa algoritmo dos-punteros O(n) y O(1) memoria. Perfecto para 1_000_000 elementos; en Python el límite será memoria del array en sí (aprox 8 bytes por entero si son int pequeños, pero en CPython hay overhead — para datos muy grandes convendría usar array('l') o numpy).

* Si los datos vienen en streaming, se necesitaría otra estrategia (hash con ventana o estructura externa). Aquí asumimos acceso aleatorio al array ordenado.