from .serializers import ProductoSerializer #Importamos el serializador
from .models import Producto #Importamos el modelo Producto
from rest_framework.views import APIView #Importamos la herramienta que permite crear vistas basadas en clases
from rest_framework.response import Response #Importamos la herramienta que permite devolver respuestas
from rest_framework import status #importamos la libreria que permite ver los estados

class  ProductoAPIView(APIView):

    def get(self, request):
        productos = Producto.objects.all() #Pedimos al modelo todos los productos
        productos_serializados = ProductoSerializer(productos, many=True) #Convertirmos a JSON los productos
        return Response(productos_serializados.data, status=status.HTTP_200_OK) #Enviamos los productos en formato JSON
    
    def post(self, request):
        producto_serializado = ProductoSerializer(data=request.data) #Convertimos el JSON recibido a un objeto del modelo Producto
        if producto_serializado.is_valid():
            producto_serializado.save() #Si el JSON es válido, guardamos el nuevo producto en la base de datos
            return Response(producto_serializado.data, status=status.HTTP_201_CREATED) #Devolvemos el producto creado en formato JSON
        return Response(producto_serializado.errors, status=status.HTTP_400_BAD_REQUEST) #Si los campos del formulario no son correcto 
                                                                                        #es una petición invalida

class ProductoDetailAPIView(APIView):

    def get(self, request, pk):
        producto = Producto.objects.get(pk=pk)#Obtenemos el producto
        if producto is not None:
            producto_serializado = ProductoSerializer(producto) #Convertimos a JSON el producto
            return Response(producto_serializado.data, status=status.HTTP_200_OK) #Devolvemos el producto en formato JSON
        return Response(status=status.HTTP_404_NOT_FOUND) #Si no existe, devolvemos un error 404

    def put(self, request, pk):
        producto = Producto.objects.get(pk=pk) #Obtenemos el producto
        if producto is not None:
            producto_serializado = ProductoSerializer(producto, data=request.data) #Convertimos el JSON recibido a un objeto del modelo Producto
            if producto_serializado.is_valid():
                producto_serializado.save() #Si el JSON es válido, actualizamos el producto en la base de datos
                return Response(producto_serializado.data, status=status.HTTP_200_OK) #Devolvemos el producto actualizado en formato JSON
            return Response(producto_serializado.errors, status=status.HTTP_400_BAD_REQUEST) #Si los campos del formulario no son correcto es una petición invalida
        return Response(status=status.HTTP_404_NOT_FOUND) #Si no existe, devolvemos un error 404

    def delete(self, request, pk):
        producto = Producto.objects.get(pk=pk) #Obtenemos el producto
        if producto is not None:
            producto.delete() #Eliminamos el producto de la base de datos
            return Response(status=status.HTTP_204_NO_CONTENT) #Devolvemos un estado 204 No Content
        return Response(status=status.HTTP_404_NOT_FOUND) #Si no existe, devolvemos un error 404
    
    