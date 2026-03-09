from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Tag, Scope


class RelationshipInlineFormset(BaseInlineFormSet):
    def clean(self):
        quantity = len([tag['tag'] for tag in self.cleaned_data
                        if tag.get('is_main', False) == True])
        if quantity == 0:
            raise ValidationError('Не выбран главный ТЭГ')
        if quantity > 1:
            raise ValidationError('Выбраны несколько главных ТЕГОВ')
        return super().clean()


class RelationshipInline(admin.TabularInline):
    model = Scope
    formset = RelationshipInlineFormset
    extra = 1


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [RelationshipInline]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    pass