from django.urls import path
from django.urls import path
from .views import RegisterView
from .views import ProfileView
from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView,)
from .views import (VehicleListCreateView,VehicleDetailView,)
from .views import (BookingListCreateView, BookingDetailView,)
from .views import (ReviewListCreateView,ReviewDetailView,)
from .views import DashboardView
from .views import (VehicleSearchView,VehicleFilterView,)
from .views import (CheckAvailabilityView,AvailableVehiclesView,)
from .views import (BookingReportView,RevenueReportView,VehicleReportView,UserReportView,ReviewReportView,MonthlyRevenueReportView,)
from .views import (CreateOrderView,VerifyPaymentView,PaymentHistoryView,PaymentDetailView,RefundPaymentView,)
from .views import (ChangePasswordView,ForgotPasswordView,ResetPasswordView)

urlpatterns = [
    # Authentication
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", TokenObtainPairView.as_view(), name="login"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path('profile/', ProfileView.as_view(), name='profile'),

    # Vehicle
    path('vehicles/', VehicleListCreateView.as_view()),
    path('vehicles/<int:pk>/', VehicleDetailView.as_view()),

    # Booking
    path("bookings/", BookingListCreateView.as_view()),
    path("bookings/<int:pk>/", BookingDetailView.as_view()),

    #Review
    path("reviews/",ReviewListCreateView.as_view(),name="review-list"),
    path("reviews/<int:pk>/",ReviewDetailView.as_view(),name="review-detail"),

    #Dashboard
    path("dashboard/",DashboardView.as_view(),name="dashboard",),

    #Serach
    path('search/',VehicleSearchView.as_view(),name='vehicle-search'),

    #Fliters
    path('filter/',VehicleFilterView.as_view(),name='vehicle-filter'),

    #CheckAvailability
    path('check-availability/',CheckAvailabilityView.as_view(),name='check-availability'),
    #AvailableVehiclesView
    path('available-vehicles/',AvailableVehiclesView.as_view(),name='available-vehicles'),
    #BookedDatesView
    # path('booked-dates/<int:pk>/',BookedDatesView.as_view(),name='booked-dates'),

    #BookingReportView
    path('reports/bookings/',BookingReportView.as_view(),name='booking-report'),
    #RevenueReportView
    path('reports/revenue/',RevenueReportView.as_view(),name='revenue-report'),
    #VehicleReportView
    path('reports/vehicles/',VehicleReportView.as_view(),name='vehicle-report'),
    #UserReportView
    path('reports/users/',UserReportView.as_view(),name='user-report'),
    #ReviewReportView
    path('reports/reviews/',ReviewReportView.as_view(),name='review-report'),
    #MonthlyRevenueReportView
    path('reports/monthly-revenue/',MonthlyRevenueReportView.as_view(),name='monthly-revenue'),


    #CreateOrderView
    path('payment/create-order/',CreateOrderView.as_view(),name='create-order'),
    #VerifyPaymentView
    path('payment/verify/',VerifyPaymentView.as_view(),name='verify-payment'),
    #PaymentHistoryView
    path('payment/history/',PaymentHistoryView.as_view(),name='payment-history'),
    #PaymentDetailView
    path('payment/<int:pk>/',PaymentDetailView.as_view(),name='payment-detail'),
    #RefundPaymentView
    path('payment/refund/',RefundPaymentView.as_view(),name='refund-payment'),


    #ChangePasswordView
    path('change-password/',ChangePasswordView.as_view(),name='change-password'),
    #ForgotPasswordView
    path('forgot-password/',ForgotPasswordView.as_view(),name='forgot-password'),
    #ResetPasswordView
    path('reset-password/',ResetPasswordView.as_view(),name='reset-password'),
]