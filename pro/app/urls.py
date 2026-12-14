
from django.urls import path
from . import views

urlpatterns = [
    path('',views.show ,name='home'),
    # path('',views.dep,name='department'),
    # path('.',views.doc,name='docpage'),
    path('department/', views.dep, name='department'),
    path('doctors/', views.doc, name='docpage'),

    path('gm/',views.general,name='gmdep'),
    path('ortho/',views.ortho,name='orthopage'),
    path('surgery/',views.surgery,name='surgerypage'),
    path('facility/',views.fecility,name='fecilitypage'),
    path('about/',views.about,name='aboutpage'),
    path('contactus/',views.contact,name='contactpage'),
    path('booking/',views.book,name='bookingpage'),
    path('general_medicine_booking/',views.gm_book,name='gm_bookingpage'),
    path('ortho_booking/',views.ortho_book,name='ortho_bookingpage'),
    path('surjery_booking/',views.surjery_book,name='surjery_bookingpage'),
    path('registration/',views.registration,name='registration_page'),
    path('new_patient_registration/',views.new,name='new_patient'),
    path('sainu /',views.sinu,name='sainu'),
    path('v_gomas /',views.gomas,name='gomas'),
    path('aleena /',views.aleena,name='aleena'),
    path('abraham /',views.abrham,name='abraham'),
    path('edwin /',views.edwin,name='edwin'),
    path('ravi/',views.ravi,name='ravi'),
    path('dr_sainu/',views.sainu_f,name='sainu_f'),
    path('dr_abraham/',views.abraham_f,name='abraham_f'),
    path('dr_edwin/',views.edwin_f,name='edwin_f'),
    path('dr_gomas/',views.gomas_f,name='gomas_f'),
    path('dr_aleena/',views.aleena_f,name='aleena_f'),
    path('patient/',views.nwe_f,name='new'),

]
