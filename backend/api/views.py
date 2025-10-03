from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Hospital, Patient
from django.core.exceptions import ObjectDoesNotExist
import random
import string

@api_view(['POST'])
def disease_to_hospital(request):
    disease = request.data.get('disease')
    hospital_code = request.data.get('hospital_code')
    hospital_name = request.data.get('hospital_name')

    if not disease or not hospital_code or not hospital_name:
        return Response({'success': False, 'error': 'Disease, hospital code and hospital name are required'}, status=400)

    try:
        hospital = Hospital.objects.get(code=hospital_code, name=hospital_name)
    except Hospital.DoesNotExist:
        return Response({'success': False, 'error': 'Hospital not found with provided name and code'}, status=404)

    return Response({
        'success': True,
        'disease': disease,
        'hospital_name': hospital.name,
        'hospital_code': hospital.code
    })


@api_view(['POST'])
def submit_alert(request):
    hospital_code = request.data.get('hospital_code')
    hospital_name = request.data.get('hospital_name')
    disease_en = request.data.get('disease_en')
    disease_ka = request.data.get('disease_ka')

    if not hospital_code or not hospital_name or not disease_en or not disease_ka:
        return Response({'success': False, 'error': 'All fields are required'}, status=400)

    try:
        hospital = Hospital.objects.get(code=hospital_code, name=hospital_name)
    except ObjectDoesNotExist:
        return Response({'success': False, 'error': 'Hospital not found with provided name and code'}, status=404)

    # Generate unique patient code
    unique_code = 'PAT' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

    # Create and save patient (placeholder name/age)
    patient = Patient.objects.create(
        name='Anonymous',
        age=0,
        disease_en=disease_en,
        disease_ka=disease_ka,
        unique_code=unique_code,
        hospital=hospital
    )

    return Response({'success': True, 'message': 'Alert submitted successfully', 'patient_code': unique_code})
