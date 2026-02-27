from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Device, Variable, DataPoint
import json
from datetime import datetime
import uuid

def home(request):
    """Home page view"""
    return render(request, 'dashboard/home.html')

@csrf_exempt
@require_http_methods(["POST"])
def receive_data(request):
    """
    API endpoint to receive data from IoT devices
    Expects JSON with device_id, api_key, and data
    """
    try:
        data = json.loads(request.body)
        
        # Get device_id from request or generate new UUID
        device_id_str = data.get('device_id')
        
        # Validate or create UUID
        try:
            if device_id_str:
                device_id = uuid.UUID(device_id_str)
            else:
                device_id = uuid.uuid4()
        except (ValueError, AttributeError):
            # If invalid UUID provided, generate a new one
            device_id = uuid.uuid4()
        
        api_key = data.get('api_key', 'default_key')
        
        # Get or create device
        device, created = Device.objects.get_or_create(
            device_id=device_id,
            defaults={'name': f'Device {str(device_id)[:8]}', 'api_key': api_key}
        )
        
        # Save data points for each variable
        sensor_data = data.get('data', {})
        saved_count = 0
        
        for var_name, value in sensor_data.items():
            # Get or create variable
            variable, created = Variable.objects.get_or_create(
                device=device,
                name=var_name,
                defaults={'unit': 'auto'}
            )
            
            # Create data point
            DataPoint.objects.create(
                variable=variable,
                value=float(value),
                timestamp=datetime.now()
            )
            saved_count += 1
        
        return JsonResponse({
            'status': 'success',
            'message': f'Saved {saved_count} data points',
            'device': str(device.device_id)
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            'status': 'error',
            'message': 'Invalid JSON'
        }, status=400)
    
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=500)

def get_latest_data(request):
    """
    API endpoint to get latest data for all variables
    """
    try:
        # Get the most recent device
        device = Device.objects.latest('created_at')
        
        # Get variables for this device
        variables = Variable.objects.filter(device=device)
        
        result = {}
        
        for variable in variables:
            # Get last 20 data points for each variable
            datapoints = DataPoint.objects.filter(
                variable=variable
            ).order_by('-timestamp')[:20]
            
            result[variable.name] = {
                'values': [dp.value for dp in reversed(datapoints)],
                'timestamps': [dp.timestamp.strftime('%H:%M:%S') for dp in reversed(datapoints)]
            }
        
        return JsonResponse(result)
        
    except Device.DoesNotExist:
        return JsonResponse({
            'status': 'error',
            'message': 'No devices found'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=500)

def view_dashboard(request):
    """Dashboard view"""
    return render(request, 'dashboard/view_dashboard.html')
