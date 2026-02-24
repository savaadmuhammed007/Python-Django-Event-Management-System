from django.shortcuts import render, redirect, get_object_or_404
from .models import Event
from .forms import EventForm

def add_event(request):
    if request.method == "POST":
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('event_list')  # redirect after submit
    else:
        form = EventForm()

    return render(request, 'add_event.html', {'form': form})

def event_list(request):
    events = Event.objects.all().order_by('-created_at')
    return render(request, 'event_list.html', {'events': events})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, 'event_detail.html', {'event': event})

def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == "POST":
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm(instance=event)

    return render(request, 'event_update.html', {'form': form, 'event': event})

def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if request.method == "POST":
        event.delete()
        return redirect('event_list')

    return render(request, 'event_delete.html', {'event': event})
