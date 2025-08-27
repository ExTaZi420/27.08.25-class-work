from django.shortcuts import render, HttpResponse
from .models import Company, Product


def create_push(request):
    company_create = Company.objects.create(name = "EXTAZI")
    company_create.product_set.create(name = "Булка", price = 25,)
    company_create.product_set.create(name = "Морожено MAXIDUO с печенькой", price = 220,)
    company_create.product_set.create(name = "Шампиньоны", price = 26)
    company_create.product_set.create(name = "Сникерс", price = 95)
    

def index(request):
    # Получение id связанной с товарами компании 
    name = Product.objects.get(id=1).company.id
    print(name)

    # получение названия связанной с товаром компании
    name1 = Product.objects.get(id=1).company.name
    print(name1)

    # получение товаров, которые принадлежат к компании "EXTAZI"
    name2 = Product.objects.filter(company__name="EXTAZI")
    print(name2)




    # С помощью выражения модель__свойство (два подчеркивания) можно использовать свойство главной модели для фильтрации по объектам зависимой модели.

    # Хотя с точки зрения модели Company она не имеет никаких свойств, которые связывали бы ее с моделью Product. Но с помощью синтаксиса


    # переменная extazi для того чтобы работать с товарами из компании "EXTAZI"
    extazi = Company.objects.get(name="EXTAZI")

    # получение всех товаров
    a = extazi.product_set.all()
    print(a)
    
    # получение количества товаров
    b = extazi.product_set.count()
    print(b)

    # получение товаров, название которых начинается на "MAXIDUO" (Работает только с английским названием)
    v = extazi.product_set.filter(name__startwith="MAXIDUO")
    print(v)
 


    # Причем с помощью выражения _set можно выполнять операции добавления, изменения, удаления объектов зависимой модели из главной модели.

    # создаем объект Company
    # apple = Company.objects.create(name="Apple")


    return HttpResponse()