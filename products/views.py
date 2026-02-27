from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from .serializers import ProductSerializer
from .store import products, generate_id
from rest_framework.pagination import PageNumberPagination


class ProductPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = "page_size"


class ProductViewSet(viewsets.ViewSet):
    pagination_class = ProductPagination

    def list(self, request):
        product_list = list(products.values())

        paginator = self.pagination_class()
        page = paginator.paginate_queryset(product_list, request)

        if page is not None:
            return paginator.get_paginated_response(page)

        return Response(product_list)

    def retrieve(self, request, pk=None):
        product = products.get(pk)
        if not product:
            raise NotFound("Product not found.")
        return Response(product)

    def create(self, request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product_id = generate_id()
        product = serializer.validated_data
        product["id"] = product_id
        products[product_id] = product

        return Response(
            {"status": "success", "data": product},
            status=status.HTTP_201_CREATED,
        )

    def update(self, request, pk=None):
        if pk not in products:
            raise NotFound("Product not found.")

        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        updated_product = serializer.validated_data
        updated_product["id"] = pk
        products[pk] = updated_product

        return Response({"status": "success", "data": updated_product})

    def destroy(self, request, pk=None):
        if pk not in products:
            raise NotFound("Product not found.")

        del products[pk]
        return Response({"status": "success", "message": "Deleted successfully"})