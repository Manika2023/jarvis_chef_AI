from django.shortcuts import render,redirect
from django.views import View
from jarvischef.forms import RecipeForm
from jarvischef.langchain import askJarvisChef

# Create your views here.

class Home(View):
     def get(self,request):
          # ai is using
          ai_recipe=request.session.get('ai_recipe','')
          print("ai recipe",ai_recipe)
          form=RecipeForm()
          return render(request,'jarvischef/home.html',{'form':form,'ai_recipe':ai_recipe})
     def post(self,request):
          form=RecipeForm(request.POST)     
          if form.is_valid():
               recipe_message = form.cleaned_data['recipe_message']

               # ai is using
               ai_res_recipe=askJarvisChef(recipe_message)
               request.session['ai_recipe']=ai_res_recipe
               print(recipe_message)
          # reset the form
          form=RecipeForm() 
          return redirect('/')