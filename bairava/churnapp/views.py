from django.shortcuts import render


def calculate_rate(request):

    lost=float(request.POST.get("CustLost",'0'))
    init=float(request.POST.get("InitCust",'0'))

    if request.method == 'POST':
        if init != 0:
            ChurnRate = (lost/init)*100
        else:
            ChurnRate = 0
    else:
        ChurnRate = 0

    print(f"Lost Customer: {lost}numbers \n Initial Customer: {init}numbers \n Churn Rate: {ChurnRate}")
    return render(request, "churnapp/math.html",{"init": init, "lost": lost, "ChurnRate": ChurnRate})
