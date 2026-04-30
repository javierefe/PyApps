from django.shortcuts import render, HttpResponse, redirect
from miapp.models import Article
from django.db.models import Q
from miapp.forms import FormArticle
from django.contrib import messages
# Create your views here.
#requwest recibir datos

layout = """

<h1> Sitio web con django </h1>
<hr/>
<ul>
    <li>
        <a href="/inicio">Inicio</a>
    </li>
    <li>
        <a href="/hola-mundo">Hola Mundo</a>
    </li>
    <li>
        <a href="/pagina-pruebas">Pagina de pruebas</a>
    </li>
    <li>
        <a href="/contacto">Contacto</a>
    </li>
</ul>
<hr/>
"""
def index(request):
    """
    html = 
        <h1>Inicio</h1>
        <p> Años hasta el 2050</p>
        <ul>
    
    for year in range(2020,2051):
        html += f"<li> {str(year)}</li>"

    html += "</ul"
    """
    year = 2021
    hasta = range(year, 2051)
    nombre = 'Javier Flores'
    lenguajes = ['Javascript', 'Springboot','Python', 'PHP']
    
    return render(request, 'index.html', {
        'title':'Inicio',
        'mi_variable': 'Soy un dato que esta en la vista',
        'nombre': nombre,
        'lenguajes':lenguajes,
        'years' : hasta
    })

def hola_mundo(request):
    #return HttpResponse(layout + "Hola mundo con Django!!")
    return render(request, 'hola_mundo.html')
    
def pagina(request, redirigir=0):

    if redirigir == 1:
       # return redirect('/inicio/')
       return redirect('contacto', nombre="Miguel",apellido="Quispe")

    return render(request, 'pagina.html', {
        'texto':'Este mi texto',
        'lista':['uno','dos' ,'tres']
    })
    

def contacto(request, nombre="", apellido=""):
    """
    html="" 

    if nombre and apellido:
        html += "el nombre completo es el siguiente: "
        html += f"<h3>{nombre} {apellido}</h3>"
    else:
        
        if nombre:
            html += "el nombre es :"
            html +=f"<h3>{nombre}</h3>"
    
   # return HttpResponse(layout + f"<h2>Contacto</h2>" + html)
   """
    
    return render(request, 'contacto.html')


"""
def crear_articulo(request):

    articulo = Article(
        title = 'Primer articulo',
        content = 'Contenido del articulo',
        public = True
    )
    articulo.save()

    return HttpResponse("Usuario Creado")
"""

def crear_articulo(request, title, content, public):
    
    articulo = Article(
        title = title,
        content = content,
        public = public
    )
    articulo.save()

    return HttpResponse(f"Articulo creado: {articulo.title} - {articulo.content}")

def save_articulo(request):

    if request.method == 'POST':

        title = request.POST['title']
        content = request.POST['content']
        public = request.POST['public']

        articulo = Article(
            title = title,
            content = content,
            public = public
        )
        articulo.save()

        return HttpResponse(f"Articulo creado: {articulo.title} - {articulo.content}")
    else:
        return HttpResponse("<h2>No se ha creado ningun articulo</h2>")

def create_article(request):

    return render(request, 'create_article.html') 

def crete_full_article(request):

    if request.method == 'POST':
        formulario = FormArticle(request.POST)

        if formulario.is_valid():
            data_form = formulario.cleaned_data

            title = data_form.get('title')
            content = data_form['content']
            public = data_form['public']

            articulo = Article(
                title = title,
                content = content,
                public = public
            )
            articulo.save()

            #crear mensaje flash(sesion q solo se muestra una sola vez)

            messages.success(request, f'Has creado correctamente el articulo {articulo.id}')

            return redirect('articulos')
            #return HttpResponse(title + ' ' + content + ' ' + str(public))
    else:
        formulario = FormArticle()

    return render(request, 'create_full_article.html',{
        'form' : formulario
    })


def articulo(request):

    try:
        articulo = Article.objects.get(title="superman", public=False)
        response = f"Articulo: {articulo.title}"
    except:
        response = "<h1>Articulo no encontrado</h1>"
    return HttpResponse(response)

def editar_articulo(request, id):

    articulo = Article.objects.get(pk=id)

    articulo.title = "Batman"
    articulo.content = "Pelicula del 2017"
    articulo.public = True
    articulo.save()

    return HttpResponse(f"Articulo editado: {articulo.title} - {articulo.content}")

def listar_articulo(request):

    articulos = Article.objects.filter(public=True).order_by('-id')
    #articulos = Article.objects.all()
    #articulos = Article.objects.order_by('title')[:3]  un limite a la consulta <-----
    
    #articulos = Article.objects.filter(title="Batman")

    #lookups
    #articulos = Article.objects.filter(title__contains="articulo")
    #articulos = Article.objects.filter(title__exact="Batman")
    #articulos = Article.objects.filter(title__iexact="Batman") #sin case senstitive 
    #articulos = Article.objects.filter(id__gt=2)  #mas grandes que 2
    #articulos = Article.objects.filter(id__gte=2)  #mayores o iguales 2, lte menor o igual

    """
    articulos = Article.objects.filter(
                                    title = "Articulo",
                                    #public = True
                                ).exclude(
                                    public=True
                                )
    articulos = Article.objects.raw("SELECT * FROM miapp_article WHERE title='Articulo' AND public=0" )
    """

    """
    #condiciones con OR
    articulos = Article.objects.filter(
        Q(title__contains = "2") | Q(title__contains = "3")
    )
    """
    return render(request, 'articulos.html', {'articulos': articulos})


def borrar_articulo(request, id):

    articulo = Article.objects.get(pk=id)
    articulo.delete()

    return redirect('articulos')