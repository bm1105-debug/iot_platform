from django.contrib import admin
from .models import Device, Variable, DataPoint, Dashboard, Widget

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ('device_id', 'name', 'user', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('device_id', 'name', 'api_key')
    readonly_fields = ('device_id', 'created_at')
    
    fieldsets = (
        ('Device Information', {
            'fields': ('device_id', 'name', 'api_key', 'user')
        }),
        ('Timestamps', {
            'fields': ('created_at',)
        }),
    )

@admin.register(Variable)
class VariableAdmin(admin.ModelAdmin):
    list_display = ('name', 'device', 'unit')
    list_filter = ('device',)
    search_fields = ('name', 'device__name')
    
    fieldsets = (
        ('Variable Information', {
            'fields': ('device', 'name', 'unit')
        }),
    )

@admin.register(DataPoint)
class DataPointAdmin(admin.ModelAdmin):
    list_display = ('variable', 'value', 'timestamp')
    list_filter = ('timestamp', 'variable__device')
    search_fields = ('variable__name', 'variable__device__name')
    date_hierarchy = 'timestamp'
    readonly_fields = ('timestamp',)
    
    fieldsets = (
        ('Data Point Information', {
            'fields': ('variable', 'value', 'timestamp')
        }),
    )

@admin.register(Dashboard)
class DashboardAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('name', 'user__username')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Dashboard Information', {
            'fields': ('name', 'user')
        }),
        ('Timestamps', {
            'fields': ('created_at',)
        }),
    )

@admin.register(Widget)
class WidgetAdmin(admin.ModelAdmin):
    list_display = ('title', 'dashboard', 'widget_type', 'variable', 'position')
    list_filter = ('widget_type', 'dashboard')
    search_fields = ('title', 'dashboard__name', 'variable__name')
    
    fieldsets = (
        ('Widget Information', {
            'fields': ('dashboard', 'variable', 'widget_type', 'title', 'position')
        }),
    )
