from django.shortcuts import redirect, render
from .forms import EntryForm
from .models import Entry


def guestbook_page(request):
    if request.method == 'POST':
        form = EntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('guestbook')
    else:
        form = EntryForm()

    entries = Entry.objects.order_by('-submitted_at')
    return render(request, 'guestbook/guestbook.html', {
        'form': form,
        'entries': entries,
    })