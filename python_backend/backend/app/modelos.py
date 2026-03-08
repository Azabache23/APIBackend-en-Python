import json

class Cliente:
    # El constructor
    def __init__(self, _id, nombre, ubicacion, nif):
        self._id = _id
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.nif = nif
        
    def to_dict(self):
        # Convertimos el objeto en un diccionario simple
        return 
        {
            "nombre": self.nombre,
            "ubicacion": self.ubicacion,
            "nif": self.nif
        }