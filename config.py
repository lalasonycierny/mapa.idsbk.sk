"""Zdieľané konštanty pre aggregate.py a analyze.py.

aggregate.py beží lokálne (priamo alebo cez collector.py, ktorý ho
importuje ako súrodenecký modul) a analyze.py v GitHub workflow
(python analyze.py z koreňa repa). Oba skripty aj tento modul sú
v koreni repa, takže `from config import ...` funguje v oboch
prostrediach a hodnoty sa nemôžu rozísť.
"""

DELAY_CAP = 30        # strop meškania na pozorovanie (min); vozidlá stojace na
                      # konečnej/vo vozovni majú meškanie aj cez 1 000 min a
                      # bez stropu skresľujú priemery aj heatmapu.
GRID = 0.004          # veľkosť bunky heatmapy v stupňoch (~450 m x 300 m)
