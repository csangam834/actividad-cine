class Pelicula:
    def __init__(self, titulo,genero, duracion,clasificacion,descripcion):
        self.titulo = titulo
        self.genero=genero
        self.duracion = duracion
        self.clasificacion=clasificacion
        self.descripcion=descripcion
        
class Sala: 
    def __init__(self,num_sala,capacidad_total):
        self.num_sala=num_sala
        self.capacidad_total=capacidad_total
