import tkinter as tk
from tkinter import ttk

class CarTable(ttk.Frame):
    COLUMS = ("Id", "brand", "model", "year", "price", "color", "mileage")
    COLUMS_NAME = {
        'id': 'ID',
        'brand': 'Značka',
        'model': 'Model',
        'year': 'Rok',
        'price': 'Cena (Kč)',
        'color': 'Barva',
        'mileage': 'Najeto (km)'
    }