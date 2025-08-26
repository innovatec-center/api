from .models import Producto #Importamos el modelo Producto
from rest_framework import serializers #Importamos las herramientas de serialización

#En la siguiente clase definimos el serializador para el modelo Producto
class ProductoSerializer(serializers.ModelSerializer): 
    class Meta:
        model = Producto #Indicamos que el serializador es para el modelo Producto
        fields = '__all__' #Indicamos que el serializador trabajará con todos los campos de Producto

        #Tambien se puede cololar de las siguientes maneras:
        #fields = ["id","nombre","precio"] #si quisieras trabajar solo con esos campos u otros
        #exclude = ["stock"] #si quisieras que se muestre todo menos el campo stock
