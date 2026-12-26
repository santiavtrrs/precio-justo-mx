"""Detecta precios enganosos comparando contra la mediana."""
import statistics
def analizar(precios,precio):
    med=statistics.median(precios)
    dif=(precio-med)/med*100
    return {"mediana":med,"diferencia_pct":round(dif,1),"sospechoso":dif<-35 or dif>60}
if __name__=="__main__":
    print(analizar([30000,31000,32000,31500],27999))
