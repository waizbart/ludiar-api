from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title


class Page(models.Model):
    book = models.ForeignKey(
        Book, on_delete=models.CASCADE, related_name="pages")
    number = models.PositiveIntegerField()
    title = models.CharField(max_length=200, blank=True, default="")

    class Meta:
        unique_together = ("book", "number")

    def __str__(self):
        return f"{self.book.title} - p.{self.number}"


class ARObject(models.Model):
    slug = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=120)

    glb_file = models.FileField(
        upload_to='objects/models/', blank=True, null=True)
    usdz_file = models.FileField(
        upload_to='objects/models/', blank=True, null=True)
    icon = models.ImageField(upload_to='objects/icons/', blank=True, null=True)
    audio_file = models.FileField(
        upload_to='objects/audio/', blank=True, null=True)

    def __str__(self):
        return self.name

    def get_assets_dict(self, request=None):
        """Retorna dicionário com URLs completas dos assets"""
        assets = {}

        if self.glb_file:
            url = self.glb_file.url
            if request:
                url = request.build_absolute_uri(url)
            assets['glb'] = url

        if self.usdz_file:
            url = self.usdz_file.url
            if request:
                url = request.build_absolute_uri(url)
            assets['usdz'] = url

        if self.icon:
            url = self.icon.url
            if request:
                url = request.build_absolute_uri(url)
            assets['icon'] = url

        if self.audio_file:
            url = self.audio_file.url
            if request:
                url = request.build_absolute_uri(url)
            assets['audio'] = url

        return assets


class PageObject(models.Model):
    page = models.ForeignKey(
        Page, on_delete=models.CASCADE, related_name="page_objects")
    obj = models.ForeignKey(
        ARObject, on_delete=models.CASCADE, related_name="as_on_pages")

    class Meta:
        unique_together = ("page", "obj")
        ordering = ["id"]


class PageQRCode(models.Model):
    page = models.ForeignKey(
        Page, on_delete=models.CASCADE, related_name="qrcodes")
    code = models.CharField(max_length=16, unique=True)  # ex: "AB12CD"
    active = models.BooleanField(default=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.code
