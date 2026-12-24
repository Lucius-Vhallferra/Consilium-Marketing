"""Compara dos ventanas contiguas de una exportación temporal de Google Trends."""
import argparse
import csv
import datetime
import re
import unicodedata
from pathlib import Path

def normalize(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower().strip())
                   if not unicodedata.combining(c))

def read_table(path):
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    for sep in (',', ';', '\t'):
        rows = [[x.strip() for x in r] for r in csv.reader(lines, delimiter=sep)
                if any(x.strip() for x in r)]
        for i, row in enumerate(rows):
            if len(row)>1 and normalize(row[0]) in ('dia','day','week','semana','mes','month','date','fecha'):
                return row, rows[i+1:]
    raise ValueError('Se requiere el CSV temporal con encabezado Día, Semana o Mes y fechas ISO.')

def series_date(s):
    if re.fullmatch(r'\d{4}-\d{2}',s):
        s += '-01'
    return datetime.date.fromisoformat(s)

def bounds(cell):
    if cell.replace(' ','') == '<1':
        return 0, 1
    if not cell.isdigit() or not 0 <= int(cell) <= 100:
        raise ValueError(f'Índice inválido o ausente {cell!r}. Revisa el CSV.')
    return int(cell),int(cell)

def average(rows, j):
    pairs = [bounds(r[j]) for r in rows]
    return tuple(sum(v)/len(rows) for v in zip(*pairs))

def display(pair):
    a,b = pair
    return f'{a:.2f}' if a==b else f'[{a:.2f}, {b:.2f}]'

def compare(path,n):
    header,rows=read_table(path)
    if n<1 or len(rows)<2*n:
        raise ValueError('Indica una ventana positiva con al menos dos ventanas de datos.')
    rows=rows[-2*n:]
    if any(len(r)!=len(header) for r in rows):
        raise ValueError('Faltan columnas o sobran valores.')
    dates=[series_date(r[0]) for r in rows]
    unit=normalize(header[0])
    for a,b in zip(dates,dates[1:]):
        gap=(b-a).days
        month=(b.year-a.year)*12+b.month-a.month==1 and a.day==b.day
        if unit in ('date','fecha'):
            unit={1:'dia',7:'semana'}.get(gap,'mes')
        if not (month if unit in ('month','mes') else gap==(7 if unit in ('semana','week') else 1)):
            raise ValueError('Fechas discontinuas o desordenadas.')
    output=[f'Intervalos etiquetados {dates[0]} a {dates[n-1]} frente a {dates[n]} a {dates[-1]}',
            'Índice relativo. Verifica que la última fila esté completa. Los rangos acotan valores <1.']
    for j,name in enumerate(header[1:],1):
        old,new=average(rows[:n],j),average(rows[n:],j)
        delta=new[0]-old[1],new[1]-old[0]
        output.append(f'{name} | media anterior {display(old)} | reciente {display(new)} | cambio en puntos {display(delta)}')
    return '\n'.join(output)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archivo',type=Path)
    parser.add_argument('intervalos',type=int)
    args=parser.parse_args()
    try:
        print(compare(args.archivo,args.intervalos))
    except (ValueError,OSError,csv.Error) as exc:
        parser.error(str(exc))
