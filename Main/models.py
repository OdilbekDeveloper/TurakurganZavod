from django.db import models
from django.urls import reverse
from django.utils import timezone


class Slider(models.Model):
    title = models.CharField(max_length=255)
    title_en = models.CharField(max_length=255, blank=True, default='')
    title_uz = models.CharField(max_length=255, blank=True, default='')
    text = models.TextField()
    text_en = models.TextField(blank=True, default='')
    text_uz = models.TextField(blank=True, default='')
    img = models.ImageField(upload_to='slider/')

    def __str__(self):
        return self.title_en or self.title

    def get_title(self, lang='en'):
        if lang == 'en' and self.title_en:
            return self.title_en
        if lang == 'uz' and self.title_uz:
            return self.title_uz
        return self.title

    def get_text(self, lang='en'):
        if lang == 'en' and self.text_en:
            return self.text_en
        if lang == 'uz' and self.text_uz:
            return self.text_uz
        return self.text


class Info(models.Model):
    logo = models.ImageField(upload_to='logo/', blank=True, null=True)
    name = models.CharField(max_length=255)
    name_en = models.CharField(max_length=255, blank=True, default='')
    name_uz = models.CharField(max_length=255, blank=True, default='')
    location = models.CharField(max_length=255)
    location_en = models.CharField(max_length=255, blank=True, default='')
    location_uz = models.CharField(max_length=255, blank=True, default='')
    phone_uz = models.CharField(max_length=255)
    phone_ru = models.CharField(max_length=255, blank=True, default='')
    phone_2 = models.CharField(max_length=255, blank=True, default='')
    email = models.EmailField()
    timetable = models.CharField(max_length=255)
    timetable_en = models.CharField(max_length=255, blank=True, default='')
    timetable_uz = models.CharField(max_length=255, blank=True, default='')

    def __str__(self):
        return self.name_en or self.name

    def get_name(self, lang='en'):
        if lang == 'en' and self.name_en:
            return self.name_en
        if lang == 'uz' and self.name_uz:
            return self.name_uz
        return self.name

    def get_location(self, lang='en'):
        if lang == 'en' and self.location_en:
            return self.location_en
        if lang == 'uz' and self.location_uz:
            return self.location_uz
        return self.location

    def get_timetable(self, lang='en'):
        if lang == 'en' and self.timetable_en:
            return self.timetable_en
        if lang == 'uz' and self.timetable_uz:
            return self.timetable_uz
        return self.timetable


class Category(models.Model):
    slug = models.SlugField(max_length=100, unique=True, blank=True, null=True)
    title = models.CharField(max_length=255)
    title_en = models.CharField(max_length=255, blank=True, default='')
    title_uz = models.CharField(max_length=255, blank=True, default='')
    text = models.TextField()
    text_en = models.TextField(blank=True, default='')
    text_uz = models.TextField(blank=True, default='')
    logo = models.ImageField(upload_to='categories/', blank=True, null=True)
    icon = models.CharField(max_length=50, blank=True, default='cog')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.title_en or self.title

    def get_title(self, lang='en'):
        if lang == 'en' and self.title_en:
            return self.title_en
        if lang == 'uz' and self.title_uz:
            return self.title_uz
        return self.title

    def get_text(self, lang='en'):
        if lang == 'en' and self.text_en:
            return self.text_en
        if lang == 'uz' and self.text_uz:
            return self.text_uz
        return self.text


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
    )
    img = models.ImageField(upload_to='product/')
    name = models.CharField(max_length=255)
    name_en = models.CharField(max_length=255, blank=True, default='')
    name_uz = models.CharField(max_length=255, blank=True, default='')
    description = models.TextField()
    description_en = models.TextField(blank=True, default='')
    description_uz = models.TextField(blank=True, default='')
    gost_code = models.CharField(max_length=120, blank=True, default='')
    material = models.CharField(max_length=160, blank=True, default='')
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.name_en or self.name

    def get_absolute_url(self):
        return reverse('product-detail', kwargs={'pk': self.pk})

    def get_name(self, lang='en'):
        if lang == 'en' and self.name_en:
            return self.name_en
        if lang == 'uz' and self.name_uz:
            return self.name_uz
        return self.name

    def get_description(self, lang='en'):
        if lang == 'en' and self.description_en:
            return self.description_en
        if lang == 'uz' and self.description_uz:
            return self.description_uz
        return self.description


class Client(models.Model):
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=255, blank=True, default='')
    role_en = models.CharField(max_length=255, blank=True, default='')
    role_uz = models.CharField(max_length=255, blank=True, default='')
    idea = models.TextField()
    idea_en = models.TextField(blank=True, default='')
    idea_uz = models.TextField(blank=True, default='')
    rate = models.IntegerField(default=5)

    def __str__(self):
        return f"{self.name} ({self.rate}/5)"

    def clamped_rate(self):
        return max(1, min(5, int(self.rate or 5)))

    def get_role(self, lang='en'):
        if lang == 'en' and self.role_en:
            return self.role_en
        if lang == 'uz' and self.role_uz:
            return self.role_uz
        return self.role

    def get_idea(self, lang='en'):
        if lang == 'en' and self.idea_en:
            return self.idea_en
        if lang == 'uz' and self.idea_uz:
            return self.idea_uz
        return self.idea


class About_model(models.Model):
    title = models.CharField(max_length=255)
    title_en = models.CharField(max_length=255, blank=True, default='')
    title_uz = models.CharField(max_length=255, blank=True, default='')
    text = models.TextField()
    text_en = models.TextField(blank=True, default='')
    text_uz = models.TextField(blank=True, default='')
    img = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.title_en or self.title

    def get_title(self, lang='en'):
        if lang == 'en' and self.title_en:
            return self.title_en
        if lang == 'uz' and self.title_uz:
            return self.title_uz
        return self.title

    def get_text(self, lang='en'):
        if lang == 'en' and self.text_en:
            return self.text_en
        if lang == 'uz' and self.text_uz:
            return self.text_uz
        return self.text


class TeamMember(models.Model):
    img = models.ImageField(upload_to='team_members')
    name = models.CharField(max_length=255)
    job = models.CharField(max_length=255)
    job_en = models.CharField(max_length=255, blank=True, default='')
    job_uz = models.CharField(max_length=255, blank=True, default='')
    facebook = models.URLField(null=True, blank=True)
    instagram = models.URLField(null=True, blank=True)
    telegram = models.URLField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} — {self.job_en or self.job}"

    def get_job(self, lang='en'):
        if lang == 'en' and self.job_en:
            return self.job_en
        if lang == 'uz' and self.job_uz:
            return self.job_uz
        return self.job


class Statistics(models.Model):
    project_finished = models.IntegerField()
    client = models.IntegerField()
    hour_work = models.IntegerField()
    award_won = models.IntegerField()

    class Meta:
        verbose_name_plural = 'Statistics'

    def __str__(self):
        return f"Stats ({self.project_finished} projects, {self.client} clients)"


class Background_Img(models.Model):
    img = models.ImageField(upload_to='bg/')
    img2 = models.ImageField(upload_to='bg/')

    def __str__(self):
        return f"Background #{self.pk}"


class Picture(models.Model):
    img = models.ImageField(upload_to='gallery/')
    caption = models.CharField(max_length=255, blank=True, default='')
    caption_en = models.CharField(max_length=255, blank=True, default='')
    caption_uz = models.CharField(max_length=255, blank=True, default='')

    def __str__(self):
        return self.caption_en or self.caption or str(self.img)

    def get_caption(self, lang='en'):
        if lang == 'en' and self.caption_en:
            return self.caption_en
        if lang == 'uz' and self.caption_uz:
            return self.caption_uz
        return self.caption


class Contact(models.Model):
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=255)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='inquiries',
    )
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name}: {self.subject}"


class Telegram_ids(models.Model):
    ids = models.BigIntegerField()

    class Meta:
        verbose_name = 'Telegram Chat ID'
        verbose_name_plural = 'Telegram Chat IDs'

    def __str__(self):
        return str(self.ids)


class Programmer(models.Model):
    img = models.ImageField(upload_to='programmers/')
    name = models.CharField(max_length=255)
    job = models.CharField(max_length=255)
    job_en = models.CharField(max_length=255, blank=True, default='')
    job_uz = models.CharField(max_length=255, blank=True, default='')
    text = models.TextField()
    text_en = models.TextField(blank=True, default='')
    text_uz = models.TextField(blank=True, default='')
    skills = models.CharField(max_length=255, blank=True, default='')
    github = models.URLField(null=True, blank=True)
    telegram = models.URLField(null=True, blank=True)
    instagram = models.URLField(null=True, blank=True)
    facebook = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.name

    def get_job(self, lang='en'):
        if lang == 'en' and self.job_en:
            return self.job_en
        if lang == 'uz' and self.job_uz:
            return self.job_uz
        return self.job

    def get_text(self, lang='en'):
        if lang == 'en' and self.text_en:
            return self.text_en
        if lang == 'uz' and self.text_uz:
            return self.text_uz
        return self.text

    def skill_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]


class Client2(models.Model):
    name = models.CharField(max_length=255)
    job = models.CharField(max_length=255)
    idea = models.TextField()
    rate = models.IntegerField(default=5)

    def __str__(self):
        return f"{self.name} ({self.job})"
