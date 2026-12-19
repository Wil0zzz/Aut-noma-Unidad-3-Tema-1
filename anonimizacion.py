"""Ejemplo educativo de generalización y supresión de datos (k-anonimato).

Todos los registros son ficticios. No sustituye una evaluación de
riesgo de reidentificación ni garantiza anonimato irreversible.
"""

import pandas as pd


def datos_simulados():
    """Crea un pequeño conjunto de datos completamente ficticio."""
    return pd.DataFrame([
        {"id": "SIM001", "nombre": "Persona A", "edad": 22, "ciudad": "Cuenca", "servicio": "Educación"},
        {"id": "SIM002", "nombre": "Persona B", "edad": 25, "ciudad": "Cuenca", "servicio": "Salud"},
        {"id": "SIM003", "nombre": "Persona C", "edad": 34, "ciudad": "Cuenca", "servicio": "Salud"},
        {"id": "SIM004", "nombre": "Persona D", "edad": 36, "ciudad": "Cuenca", "servicio": "Educación"},
        {"id": "SIM005", "nombre": "Persona E", "edad": 27, "ciudad": "Quito", "servicio": "Educación"},
        {"id": "SIM006", "nombre": "Persona F", "edad": 29, "ciudad": "Quito", "servicio": "Salud"},
        {"id": "SIM007", "nombre": "Persona G", "edad": 42, "ciudad": "Quito", "servicio": "Salud"},
        {"id": "SIM008", "nombre": "Persona H", "edad": 44, "ciudad": "Quito", "servicio": "Educación"},
    ])


def anonimizar_registros(datos, k=2):
    """Quita identificadores, generaliza edad y suprime grupos pequeños.

    Parámetros:
        datos (DataFrame): incluye id, nombre, edad, ciudad y servicio.
        k (int): tamaño mínimo para cada combinación de ciudad y edad.

    Retorna:
        DataFrame: registros generalizados con grupos de tamaño >= k.

    Nota: es un ejercicio didáctico, no un proceso de anonimización
    completo ni una garantía de privacidad.
    """
    if not isinstance(k, int) or k < 2:
        raise ValueError("k debe ser un entero igual o mayor que 2")
    obligatorias = {"id", "nombre", "edad", "ciudad", "servicio"}
    if not obligatorias.issubset(datos.columns):
        raise ValueError("Faltan columnas obligatorias")
    if datos["edad"].isna().any() or (datos["edad"] < 0).any():
        raise ValueError("Las edades deben ser válidas")
    resultado = datos.drop(columns=["id", "nombre"]).copy()
    resultado["rango_edad"] = (resultado["edad"] // 10 * 10).astype(int).astype(str) + "-" + (resultado["edad"] // 10 * 10 + 9).astype(int).astype(str)
    resultado = resultado.drop(columns=["edad"])
    tamanos = resultado.groupby(["ciudad", "rango_edad"])["servicio"].transform("size")
    return resultado.loc[tamanos >= k, ["ciudad", "rango_edad", "servicio"]].reset_index(drop=True)


def verificar_k(registros, k=2):
    """Comprueba el tamaño mínimo de grupos en los datos publicados."""
    if registros.empty:
        return True
    tamanos = registros.groupby(["ciudad", "rango_edad"]).size()
    return bool((tamanos >= k).all())


def ejecutar_ejemplo():
    originales = datos_simulados()
    publicados = anonimizar_registros(originales, k=2)
    print("REGISTROS FICTICIOS ORIGINALES (NO PUBLICAR CON DATOS REALES):")
    print(originales.to_string(index=False))
    print("\nDATOS GENERALIZADOS (MUESTRA DIDÁCTICA):")
    print(publicados.to_string(index=False))
    print(f"\nFilas originales: {len(originales)}")
    print(f"Filas tras generalización: {len(publicados)}")
    print(f"¿Se cumple k=2 en ciudad + rango_edad?: {verificar_k(publicados, 2)}")
    assert len(publicados) == 8
    assert verificar_k(publicados, 2)
    assert "nombre" not in publicados.columns and "id" not in publicados.columns
    caso_aislado = originales.copy()
    caso_aislado.loc[len(caso_aislado)] = ["SIM009", "Persona I", 61, "Loja", "Educación"]
    assert len(anonimizar_registros(caso_aislado, k=2)) == 8
    print("Pruebas automáticas: 4/4 correctas")

if __name__ == "__main__":
    ejecutar_ejemplo()
