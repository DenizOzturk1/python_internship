from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from ckeditor.fields import RichTextField

# Create your models here.
class Post(models.Model):
    user=models.ForeignKey("auth.User",on_delete=models.CASCADE,verbose_name="Yazar",related_name="posts")
    title = models.CharField(max_length=255,verbose_name="Başlık")
    content = RichTextField(verbose_name="içerik")
    created_at = models.DateTimeField(verbose_name="olusturulma tarihi",auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(verbose_name="Resim",upload_to="posts/",blank=True, null=True) #Image (upload_to="posts/",blank=True, null=True)
    slug=models.SlugField(unique=True, blank=True, null=True, editable=False, max_length=265)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})

    def get_create_url(self):
        return reverse('post_create')
    
    def get_update_url(self):
        return reverse('post_update', kwargs={'slug': self.slug})
    
    def get_delete_url(self):
        return reverse('post_delete', kwargs={'slug': self.slug})
    
    def get_unique_slug(self):
        slug = slugify(self.title.replace("ı","i"))
        unique_slug = slug
        num = 1
        while Post.objects.filter(slug=unique_slug).exists():
            unique_slug = '{}-{}'.format(slug, num)
            num += 1
        return unique_slug
    
    def save(self, *args, **kwargs):
        self.slug = self.get_unique_slug()
        return super(Post,self).save(*args, **kwargs)
    
    class Meta:
        ordering = ["-created_at","id"]

class Comment(models.Model):
    user = models.ForeignKey("auth.User", on_delete=models.CASCADE, verbose_name="Yazar",related_name="comments")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, verbose_name="Post",related_name="comments")
    content = models.TextField(verbose_name="Yorum")
    created_at = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]