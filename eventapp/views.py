from django.shortcuts import render,HttpResponse,redirect,get_object_or_404
from django.db.models import Count,Q
from .models import Event,Category,Participant
from .forms import EventForm,CategoryForm,ParticipantForm
from django.utils.timezone import now
from datetime import date

# Create your views here.

def new(request):
    # all_category = Category.objects.annotate(total_event=Count('reverse_category'))
    all_category = Category.objects.annotate(
    total_event=Count('reverse_category', distinct=True),
    total_participant=Count('reverse_category__participant', distinct=True)
)



    return render(request,'homepage.html',{'all_category':all_category})


def create_event(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_event')
    else:
        form = EventForm()
    return render(request, 'all.html', {'form': form})

def create_category(request):
    if request.method =="POST":
        form=CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_category')
    else:
            form=CategoryForm()
    return render(request,'all.html',{'form':form})
            

    
def create_participent(request):
    if request.method=="POST":
        form=ParticipantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_participent')
    else:
            form=ParticipantForm()
    return render(request,'all.html',{'form':form})

def all_events(request):
    query = request.GET.get('q')
    filter_option = request.GET.get('filter')

    all_event = Event.objects.all()

    # Search filter
    if query:
        all_event = all_event.filter(
            Q(name__icontains=query) |
            Q(location__icontains=query) |
            Q(category__name__icontains=query)
        )

    # Date filter
    if filter_option == 'today':
        all_event = all_event.filter(start_date=date.today())
    elif filter_option == 'past':
        all_event = all_event.filter(start_date__lt=date.today())
    elif filter_option == 'future':
        all_event = all_event.filter(start_date__gt=date.today())

    return render(request, 'events_list.html', {'all_event': all_event})
def edit_event(request, id):
    event = get_object_or_404(Event, id=id)

    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('all_events') 
    else:
        form = EventForm(instance=event)

    return render(request, 'index.html', {'form': form})

def delete_event(request, id):
    event = Event.objects.get(id=id)
    event.delete()
    return redirect('all_events')
