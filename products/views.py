from django.http import HttpResponse , JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Product
def home(request):
    return HttpResponse("welcome to products api")
@csrf_exempt
def create_product(request):

    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        product = Product.objects.create(
            name=name,
            price=price
        )
        return JsonResponse({
            "message": "Product created successfully",
            "id": product.id,
            "name": product.name,
            "price": str(product.price)
        })
    return JsonResponse(
        {"error": "POST method required"},
        status=405
    )
def get_product(request):
    products = Product.objects.all()
    data=[]
    for product in products:
        data.append({
            "id": product.id,
            "name": product.name,
            "price": str(product.price)
        })
    return JsonResponse(data, safe=False)

def getProductById(request,id):
    try:
        product=Product.objects.get(id=id)
        return JsonResponse({
        "id": product.id,
        "name": product.name,
        "price": str(product.price)
    })
    except Product.DoesNotExist:
        return JsonResponse({
            "error": "Product not found"
        }, status=404)
def update_product(request,id):
    if request.method == "POST": 
        try:
            product=Product.objects.get(id=id)
            price=request.POST.get("price")
            product.price=price
            product.save()
            return JsonResponse({
                "message": "Product updated successfully",
                "id": product.id,
                "name": product.name,
                "price": str(product.price)
            })
        except Product.DoesNotExist:
            return JsonResponse({
                "error": "Product not found"
            }, status=404)
    else:
        return JsonResponse({"error": "POST method required"}, status=405)

def delete_product(request, id):
    if request.method == "DELETE":
        try:
            product=Product.objects.get(id=id)
            product.delete()
            return JsonResponse({
                "message": "Product deleted successfully",
            })
        except Product.DoesNotExist:
            return JsonResponse({
                "error": "Product not found"
            }, status=404)
    else:
        return JsonResponse({"error": "DELETE method required"}, status=405)