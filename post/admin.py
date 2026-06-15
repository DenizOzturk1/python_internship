from django.contrib import admin
from.models import Post




class postAdmin(admin.ModelAdmin):

    list_display=['title','content','created_at','updated_at',"slug"]
    list_display_links=["created_at"]
    list_filter=["created_at"]
    search_fields=["title","content"]
    list_editable=["title"]
    class Meta:
        model=Post
admin.site.register(Post,postAdmin)
# Register your models here.
