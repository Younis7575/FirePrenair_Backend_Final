from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Like)
admin.site.register(ReplyComment)
admin.site.register(Group)
admin.site.register(Event)
admin.site.register(GroupMemberShipRequests)
admin.site.register(FriendRequest)
admin.site.register(Connection)
admin.site.register(Message)
admin.site.register(PrivateChat)
admin.site.register(Groupcategory)


@admin.register(PostReport)
class PostReportAdmin(admin.ModelAdmin):
    list_display = ('post', 'reporter', 'reason', 'resolved', 'created_at')
    list_filter = ('resolved',)
    actions = ['delete_reported_posts']

    @admin.action(description='Delete the reported posts')
    def delete_reported_posts(self, request, queryset):
        Post.objects.filter(id__in=queryset.values_list('post_id', flat=True)).delete()


admin.site.register(UserBlock)
