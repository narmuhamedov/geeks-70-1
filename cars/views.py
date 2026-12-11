from django.shortcuts import render
from cars.models import Car
from django.views import generic


class CarListView(generic.ListView):
    template_name = 'car_list.html'
    context_object_name = 'car'
    model = Car

    def get_queryset(self):
        return self.model.objects.all()



# def car_list_view(request):
#     if request.method == "GET":
#         car = Car.objects.all()
#     return render(request, 'car_list.html', {'car': car})