import joblib
import pandas as pd

modelo = joblib.load("modelo_credito.joblib")

def prob_riesgo(modelo,salario,monto,plazo):
    datos = pd.DataFrame({'salario':[salario],'monto':[monto],'plazo':[plazo]})
    riesgo = modelo.predict_proba(datos)[0][1]
    return riesgo

def nivel_riesgo(riesgo):
    if riesgo < 0.2:
        result = "Bajo"
    elif riesgo < 0.5:
        result = "Medio"
    else:
        result = "Alto"
    return result


def calcular_cuotas(monto,plazo,tasa):
    cuota = monto * (tasa*(1+tasa)**plazo)/((1+tasa)**plazo-1)
    return cuota


def cronograma_frances(monto: float, n_cuotas: int, tasa: float = 0.03):
    """Tabla simple de amortización (francés) con tasa fija mensual (DataFrame)."""
    import pandas as pd
    cuota = calcular_cuotas(monto, n_cuotas, tasa)
    filas, saldo = [], monto
    for mes in range(1, n_cuotas + 1):
        interes = saldo * tasa
        amort   = cuota - interes
        saldo   = saldo * (1 + tasa) - cuota
        if saldo < 0: saldo = 0.0
        filas.append({
            "mes": mes,
            "interes": round(interes, 2),
            "amortizacion": round(amort, 2),
            "cuota": round(cuota, 2),
            "saldo_fin": round(saldo, 2),
        })
    return pd.DataFrame(filas)