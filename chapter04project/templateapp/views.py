from django.shortcuts import render,HttpResponse
from .models import Product
# Create your views here.
# def index(request):
#     return HttpResponse("index...")

def defult(request):
    return render(request,"default.html")

class Teacher:
    def __init__(self,name,major):
        self.name=name
        self.major=major
def index(request):
    # meno="北部湾大学电子与信息工程学院教师"
    # languages=['C++','python','java','SQL Server']
    # student={"no":"0001","name":"张三","age":18}
    # students=[
    #     {"no": "0001", "name": "张三", "age": 18},
    #     {"no": "0002", "name": "李四", "age": 19},
    #     {"no": "0003", "name": "王五", "age": 20}
    # ]
    # import datetime
    # birthday=datetime.datetime.now()
    # # students=None
    # teacher=Teacher("李四","人工智能")
    # return render(request,"index.html",context={
    #     "students":students,
    #     "teacher":teacher,
    #     "student":student,
    #     "languages":languages,
    #     "name":"肖宝",
    #     "meno":meno,
    #     "birthday":birthday
    #     }
    # )

    Product.objects.create(name="java programm",compay='清华大学出版社',stores=100,price=100.2,make_time='2020-01-01')
    # 获取数据
    print(Product.objects.all())
    return HttpResponse("ok")