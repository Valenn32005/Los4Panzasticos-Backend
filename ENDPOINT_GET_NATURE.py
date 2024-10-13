
#Debe devolver todas las naturalezas que hay, asi como sus efectos.
nature_csv="/mnt/c/VSC/TB022/tp2/LosCuatroPanzasticos/natures.csv"
nature_names_csv="/mnt/c/VSC/TB022/tp2/LosCuatroPanzasticos/nature_names.csv"
stats_csv="/mnt/c/VSC/TB022/tp2/LosCuatroPanzasticos/stats.csv"
from getpokemons import obtener_lineas 
def obtener_nature():

    lineas_naturaleza=obtener_lineas(nature_csv)
    lineas_nombres=obtener_lineas(nature_names_csv)
    lineas_stats=obtener_lineas(stats_csv)
    naturalezas=[]
    nombres=[]
    for linea in lineas_naturaleza:
        if int(linea[0])!=0:
            naturalezas.append(int(linea[0]))
        
    for linea in lineas_nombres:
        for i in range(len(naturalezas)):
            if naturalezas[i]==int(linea[0]) and int(linea[1])==7:
                nombres.append([linea[2]])
    stats=[]
    for linea in lineas_naturaleza:
        baja=int(linea[2])
        sube=int(linea[3])
        
        sube_stat = None
        baja_stat = None
    
        for linea_stat in lineas_stats:
                if sube == int(linea_stat[0]):
                    sube_stat ="sube: "+ linea_stat[2] 
                if baja == int(linea_stat[0]):
                    baja_stat ="baja: "+linea_stat[2] 
        
        if sube_stat and baja_stat:
            stats.append([sube_stat, baja_stat])
    
    info_natures=[]
    for i in range(len(nombres)):
        info_natures.append(nombres[i]+stats[i])
    return info_natures

