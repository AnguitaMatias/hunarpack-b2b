from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Producto, Categoria

class CategoriaSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8
    def items(self):
        return Categoria.objects.all().order_by('id')
    def location(self, obj):
        return reverse('lista_productos', args=[obj.id])

class ProductoSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9
    def items(self):
        return Producto.objects.filter(activo=True).order_by('id')
    def location(self, obj):
        return reverse('detalle_producto', args=[obj.id])

class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5
    def items(self):
        return ['landing_page', 'lista_categorias']
    def location(self, item):
        return reverse(item)