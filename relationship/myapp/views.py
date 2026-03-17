from django.shortcuts import render
from .models import UserProfile,Catagory,Products

def display(request):
    search = request.POST.get('search')

    if search:
        users = UserProfile.objects.select_related('user').filter(
            user__name__icontains=search
        )
    else:
        users = UserProfile.objects.select_related('user').all()

    return render(request, 'myapp/profile.html', {'users': users})
