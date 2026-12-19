# Privacidad de Datos - Unidad 3, Tema 1

**Actividad Autónoma 5 | Cultura Digital y Sociedad**

**Autor:** Wilson Alexander Sánchez Bermeo  \n**Carrera:** Ciencia de Datos e Inteligencia Artificial (UNACH)

## Objetivo

Mostrar mediante datos **totalmente ficticios** una forma básica de disminuir la exposición de identificadores personales antes de compartir resultados.

## Archivos

- `anonimizacion.py`: datos simulados, generalización, supresión y cuatro pruebas.
- `Anonimizacion_Colab.ipynb`: cuaderno ejecutable para Google Colab.
- `requirements.txt`: dependencia pandas.
- `.gitignore`: excluye archivos temporales y datos en formato CSV.

## Ejecución

En Google Colab abre el archivo `.ipynb` y ejecuta las celdas en orden.
Para ejecutar localmente:

```bash
pip install -r requirements.txt
python anonimizacion.py
```

## ¿Qué hace?

1. Crea 8 registros ficticios.
2. Elimina los identificadores directos (`id` y `nombre`).
3. Sustituye la edad exacta por rangos de diez años.
4. Conserva solamente grupos que reúnen al menos **k=2** coincidencias de ciudad y rango de edad.
5. Comprueba la condición del ejemplo y ejecuta cuatro pruebas automáticas.

## Resultados previstos

- Originales: 8 registros.
- Generalizados: 8 registros.
- Combinaciones de `ciudad` y `rango_edad` con tamaño mínimo 2.
- Una persona simulada aislada en Loja se suprimiría del conjunto compartido.

## Precauciones éticas

Este ejemplo **no garantiza anonimato irreversible**. El valor k=2 es solo didáctico y los campos restantes podrían permitir inferencias o reidentificación si se combinan con otras fuentes. No cargar bases de datos reales ni información sensible sin autorización, evaluación de riesgos y otras salvaguardas.

## Fuentes de consulta

- GDPR: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32016R0679
- CCPA: https://oag.ca.gov/privacy/ccpa
- Sweeney (2002). *k-Anonymity: A Model for Protecting Privacy*.
