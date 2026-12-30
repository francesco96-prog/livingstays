"""Coordinate della mappa di Sicilia (versione C): da longitudine e latitudine alla posizione sulla mappa"""
import math
W,E,N,S=12.3,15.72,38.62,36.6;K=math.cos(math.radians(37.6));LARG=(E-W)*K;ALT=N-S
xy=lambda lo,la:((lo-W)*K/LARG,(N-la)/ALT)
CITTA=[(13.36,38.11,1,.16),(15.087,37.503,1,.15),(15.55,38.19,.7,.1),(15.28,37.07,.6,.1),(12.52,38.0,.5,.09),(12.44,37.8,.45,.09),(13.58,37.31,.5,.09),(14.72,36.92,.55,.11),(14.06,37.49,.4,.08),(14.25,37.07,.45,.08),(14.28,37.57,.35,.07),(12.84,37.65,.3,.07),(15.29,37.85,.35,.07)]
