import csv
from functools import reduce


def filtrar_atenciones_periodo(atenciones: list, inicio: str, fin: str) -> list:
    """Filtra atenciones entre dos fechas usando filter y lambda."""
    return list(filter(lambda a: inicio <= a.fecha <= fin, atenciones))


def extraer_resumen_anonimizado(atenciones: list) -> list:
    """Transforma atenciones en tuplas sin datos personales usando map."""
    return list(map(lambda a: (a.fecha, a.diagnostico, a.profesional), atenciones))


def consolidar_por_diagnostico(atenciones: list) -> dict:
    """Agrupa y totaliza atenciones por diagnóstico mediante reduce."""
    return reduce(
        lambda acc, a: {**acc, a.diagnostico: acc.get(a.diagnostico, 0) + 1},
        atenciones,
        {}
    )


def exportar_reporte_csv(atenciones: list, ruta_archivo: str = "reporte_geresa.csv"):
    """Exporta el resumen clínico anonimizado para la GERESA Loreto."""
    filas = extraer_resumen_anonimizado(atenciones)
    with open(ruta_archivo, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["Fecha", "Diagnostico", "Profesional"])
        escritor.writerows(filas)
