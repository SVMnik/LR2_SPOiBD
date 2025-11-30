from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Bb

from .models import Bb

def index(request):
	bbs = Bb.objects.all()
	rubrics = Rubric.objects.all()
	context = {'bbs': bbs, 'rubrics': rubrics}
	return render(request, 'bboard/index.html', context) 

from .models import Rubric

def rubric_bbs(request, rubric_id):
	bbs = Bb.objects.filter(rubric=rubric_id)
	rubrics = Rubric.objects.all()
	current_rubric = Rubric.objects.get(pk=rubric_id)
	context = {'bbs': bbs, 'rubrics': rubrics, 'current_rubric': current_rubric}
	return render(request, 'bboard/rubric_bbs.html', context)

from django.forms import ModelForm

from .models import Bb

class BbForm(ModelForm):
	class Meta:
		model = Bb
		fields = ('title', 'content', 'price', 'rubric')

from django.views.generic.edit import CreateView

from .forms import BbForm

from django.urls import reverse_lazy

class BbCreateView(CreateView):
	template_name = 'bboard/bb_create.html'
	form_class = BbForm
	success_url = reverse_lazy('index')

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context['rubrics'] = Rubric.objects.all()
		return context 