from django.shortcuts import render,HttpResponse,redirect,reverse
from .models import Movie
# Create your views here.
def add(request):
    Movie.objects.create(name='给阿嬷的情书',director='蓝鸿春',actors='李思潼 / 王彦桐 / 吴少卿',
                         publish_date='2026-05-01',period=118,rates=9.1)
    Movie.objects.create(name='姥姥的外孙', director='帕特·波尼蒂帕特', actors='李思潼 / 王彦桐 / 吴少卿',
                         publish_date='2024-05-01', period=127, rates=9.1)
    return HttpResponse("数据插入成功!")
def all(request):
    movies=Movie.objects.all() #select * from movie
    # Movie.objects.update(actors='普提蓬·阿萨拉塔纳功 / 乌萨·萨梅坎姆 / 莎琳拉·托马')
    print(movies)
    for movie in movies:
        print(movie.name,movie.actors,movie.director)
    return HttpResponse("查询成功!")
def query(request):
    movies=Movie.objects.filter(id=1)
    for movie in movies:
        print(movie.name,movie.actors,movie.director)
    return HttpResponse("查询成功!")
def update(request):
    Movie.objects.filter(id=1).update(actors='李思潼 / 王彦桐 / 吴少卿 / 郑润奇 / 王晓慧')
    return HttpResponse("更新成功")
def delete(request):
    Movie.objects.filter(id=2).delete()
    return HttpResponse("删除成功!")
# def listmovie(request):
#     # print(reverse("movie:addmovie"))
#     # print(reverse("movie:listmovie"))
#     if request.GET.get("director"):   #request.GET["director"]
#         #过滤数据
#         # movies=Movie.objects.filter(director=request.GET.get("director"))
#         movies=Movie.objects.filter(director__contains=request.GET.get("director"))
#     else:
#         movies=Movie.objects.all() #获取所有的数据
#     if request.GET.get("min"):
#         movies=movies.filter(rates__gte=float(request.GET.get("min"))) #request.GET或者request.POST中的数据都是字符串
#     if request.GET.get("max"):
#         movies = movies.filter(rates__lte=float(request.GET.get("max")))  # request.GET或者request.POST中的数据都是字符串
#
#     return render(request,"movie/listMovie.html",
#                   context={"movies":movies})
from django.db.models import Q
def listmovie(request):
    #定义空条件
    # condition= Q()
    # if request.GET.get("director"):   #request.GET["director"]
    #     condition = condition &  Q(director__contains=request.GET.get("director"))
    # if request.GET.get("min"):
    #     condition = condition & Q(rates__gte=float(request.GET.get("min"))) #request.GET或者request.POST中的数据都是字符串
    # if request.GET.get("max"):
    #     condition = condition & Q(rates__lte=float(request.GET.get("max")))  # request.GET或者request.POST中的数据都是字符串

    condition = Q()

    if request.GET.get("min"):
        condition = condition & Q(rates__gte=float(request.GET.get("min")))  # request.GET或者request.POST中的数据都是字符串
    if request.GET.get("max"):
        condition = condition & Q(rates__lte=float(request.GET.get("max")))  # request.GET或者request.POST中的数据都是字符串
    if request.GET.get("director"):  # request.GET["director"]
        condition = condition | Q(director__contains=request.GET.get("director"))
    movies=Movie.objects.filter(condition)
    return render(request,"movie/listMovie.html",context={"movies":movies})
def removiemovie(request,id):
    Movie.objects.filter(id=id).delete()
    return redirect(reverse("movie:listmovie"))

def addmovie(request):
    # print(request.method)
    if request.method=='GET':
        return render(request,
                      "movie/addMovie.html")
    else: #request.method=='POST'
        Movie.objects.create(name=request.POST.get("name"),
                             director=request.POST.get("director"),
                             actors=request.POST.get("actors"),
                             publish_date=request.POST.get("publish_date"),
                             period=int(request.POST.get("period")),
                             rates=float(request.POST.get("rates")))
        # return HttpResponse("添加成功!")
        # return redirect('/movie/listmovie')
        return redirect(reverse("movie:listmovie"))