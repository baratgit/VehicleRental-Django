from django.shortcuts import render

# Create your views here.
from datetime import datetime
from django.contrib.auth import get_user_model
from rest_framework import generics
from .serializers import RegisterSerializer, UserSerializer

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import UserSerializer
from django.db.models import Sum

from rest_framework import generics
from .models import Vehicle,Booking,Review,User
from .serializers import VehicleSerializer,BookingSerializer,ReviewSerializer,PaymentSerializer
from .permissions import IsAdminOrReadOnly
from django.db.models import Sum
from django.db.models.functions import TruncMonth

import razorpay
from django.conf import settings
from .models import Payment

from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.contrib.auth import get_user_model





User = get_user_model()


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class ProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

class VehicleListCreateView(generics.ListCreateAPIView):

    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    permission_classes = [IsAdminOrReadOnly]


class VehicleDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    permission_classes = [IsAdminOrReadOnly]

class BookingListCreateView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


class ReviewListCreateView(generics.ListCreateAPIView):

    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class DashboardView(APIView):

    def get(self, request):

        total_users = User.objects.count()

        total_vehicles = Vehicle.objects.count()

        available_vehicles = Vehicle.objects.filter(
            is_available=True
        ).count()

        booked_vehicles = Vehicle.objects.filter(
            is_available=False
        ).count()

        total_bookings = Booking.objects.count()

        pending_bookings = Booking.objects.filter(
            booking_status="Pending"
        ).count()

        confirmed_bookings = Booking.objects.filter(
            booking_status="Confirmed"
        ).count()

        cancelled_bookings = Booking.objects.filter(
            booking_status="Cancelled"
        ).count()

        total_reviews = Review.objects.count()

        revenue = Booking.objects.filter(
            payment_status="Paid"
        ).aggregate(
            Sum("total_price")
        )

        return Response({
            "total_users": total_users,
            "total_vehicles": total_vehicles,
            "available_vehicles": available_vehicles,
            "booked_vehicles": booked_vehicles,
            "total_bookings": total_bookings,
            "pending_bookings": pending_bookings,
            "confirmed_bookings": confirmed_bookings,
            "cancelled_bookings": cancelled_bookings,
            "total_reviews": total_reviews,
            "total_revenue": revenue["total_price__sum"] or 0
        })

class VehicleSearchView(APIView):

    def get(self, request):

        queryset = Vehicle.objects.all()

        name = request.GET.get('name')

        brand = request.GET.get('brand')

        vehicle_type = request.GET.get('vehicle_type')

        fuel_type = request.GET.get('fuel_type')

        transmission = request.GET.get('transmission')

        location = request.GET.get('location')


        if name:
            queryset = queryset.filter(
                name__icontains=name
            )

        if brand:
            queryset = queryset.filter(
                brand__icontains=brand
            )

        if vehicle_type:
            queryset = queryset.filter(
                vehicle_type=vehicle_type
            )

        if fuel_type:
            queryset = queryset.filter(
                fuel_type=fuel_type
            )

        if transmission:
            queryset = queryset.filter(
                transmission=transmission
            )

        if location:
            queryset = queryset.filter(
                location__icontains=location
            )


        serializer = VehicleSerializer(
            queryset,
            many=True
        )

        return Response(serializer.data)


class VehicleFilterView(APIView):


    def get(self, request):

        queryset = Vehicle.objects.all()


        min_price = request.GET.get(
            'min_price'
        )

        max_price = request.GET.get(
            'max_price'
        )

        vehicle_type = request.GET.get(
            'vehicle_type'
        )

        brand = request.GET.get(
            'brand'
        )

        is_available = request.GET.get(
            'is_available'
        )


        if min_price:

            queryset = queryset.filter(

                price_per_day__gte=min_price

            )


        if max_price:

            queryset = queryset.filter(

                price_per_day__lte=max_price

            )


        if vehicle_type:

            queryset = queryset.filter(

                vehicle_type=vehicle_type

            )


        if brand:

            queryset = queryset.filter(

                brand__icontains=brand

            )


        if is_available:

            queryset = queryset.filter(

                is_available=is_available.lower()=="true"

            )


        serializer = VehicleSerializer(

            queryset,

            many=True

        )


        return Response(

            serializer.data

        )


class CheckAvailabilityView(APIView):

    def post(self, request):

        vehicle_id = request.data.get('vehicle')
        start_date = request.data.get('start_date')
        end_date = request.data.get('end_date')

        booking_exists = Booking.objects.filter(

            vehicle_id=vehicle_id,

            booking_status='Confirmed',

            start_date__lte=end_date,

            end_date__gte=start_date

        ).exists()

        if booking_exists:

            return Response({

                "available": False,

                "message": "Vehicle already booked"

            })

        return Response({

            "available": True,

            "message": "Vehicle is available"

        })


class AvailableVehiclesView(APIView):


    def get(self,request):


        vehicles = Vehicle.objects.filter(

            is_available=True

        )


        serializer = VehicleSerializer(

            vehicles,

            many=True

        )


        return Response(

            serializer.data

        )


# class BookedDatesView(APIView):
#
#
#     def get(self,request,pk):
#
#
#         bookings = Booking.objects.filter(
#
#             vehicle_id=pk,
#
#             status='Confirmed'
#
#         )
#
#
#         data=[]
#
#
#         for booking in bookings:
#
#
#             data.append({
#
#
#                 "start_date":booking.start_date,
#
#                 "end_date":booking.end_date
#
#
#             })
#
#
#         return Response(
#
#             data
#
#         )


class BookingReportView(APIView):

    def get(self, request):

        bookings = Booking.objects.all()

        data = []

        for booking in bookings:

            data.append({

                "id": booking.id,

                "user": booking.user.username,

                "vehicle": booking.vehicle.name,

                "start_date": booking.start_date,

                "end_date": booking.end_date,

                "booking_status":
                booking.booking_status,

                "payment_status":
                booking.payment_status,

                "total_price":
                booking.total_price

            })

        return Response(data)


class RevenueReportView(APIView):


    def get(self, request):


        total = Booking.objects.filter(

            payment_status='Paid'

        ).aggregate(

            Sum(

                'total_price'

            )

        )


        return Response({

            "total_revenue":

            total['total_price__sum']

            or 0

        })


class VehicleReportView(APIView):


    def get(self, request):


        total = Vehicle.objects.count()


        cars = Vehicle.objects.filter(

            vehicle_type='Car'

        ).count()


        bikes = Vehicle.objects.filter(

            vehicle_type='Bike'

        ).count()


        available = Vehicle.objects.filter(

            is_available=True

        ).count()


        unavailable = Vehicle.objects.filter(

            is_available=False

        ).count()


        return Response({


            "total_vehicles": total,

            "cars": cars,

            "bikes": bikes,

            "available": available,

            "unavailable": unavailable

        })


class UserReportView(APIView):


    def get(self, request):


        total_users = User.objects.count()


        admins = User.objects.filter(

            role='ADMIN'

        ).count()


        customers = User.objects.filter(

            role='USER'

        ).count()


        return Response({


            "total_users":

            total_users,


            "admins":

            admins,


            "customers":

            customers


        })


class ReviewReportView(APIView):


    def get(self, request):


        total_reviews = Review.objects.count()


        five_star = Review.objects.filter(

            rating=5

        ).count()


        four_star = Review.objects.filter(

            rating=4

        ).count()


        return Response({


            "total_reviews":

            total_reviews,


            "five_star":

            five_star,


            "four_star":

            four_star


        })


class MonthlyRevenueReportView(APIView):


    def get(self, request):


        revenue = Booking.objects.filter(

            payment_status='Paid'

        ).annotate(

            month=TruncMonth(

                'booking_date'

            )

        ).values(

            'month'

        ).annotate(

            total=Sum(

                'total_price'

            )

        )


        return Response(

            revenue

        )


class CreateOrderView(APIView):


    def post(self,request):


        booking_id=request.data.get(

            'booking_id'

        )


        booking=Booking.objects.get(

            id=booking_id

        )


        client=razorpay.Client(

            auth=(

                settings.RAZORPAY_KEY_ID,

                settings.RAZORPAY_KEY_SECRET

            )

        )


        amount=int(

            booking.total_price

        )*100


        order=client.order.create({


            'amount':

            amount,


            'currency':

            'INR',


            'payment_capture':

            1


        })


        payment=Payment.objects.create(


            booking=booking,


            amount=booking.total_price,


            razorpay_order_id=order['id']


        )


        return Response({


            'order_id':

            order['id'],


            'amount':

            amount,


            'key':

            settings.RAZORPAY_KEY_ID


        })

class VerifyPaymentView(APIView):


    def post(self,request):


        order_id=request.data.get(

            'razorpay_order_id'

        )


        payment_id=request.data.get(

            'razorpay_payment_id'

        )


        signature=request.data.get(

            'razorpay_signature'

        )


        payment=Payment.objects.get(

            razorpay_order_id=order_id

        )


        payment.razorpay_payment_id=payment_id


        payment.razorpay_signature=signature


        payment.payment_status='Success'


        payment.save()


        payment.booking.payment_status='Paid'


        payment.booking.booking_status='Confirmed'


        payment.booking.save()


        return Response({


            'message':

            'Payment Successful'


        })

class PaymentHistoryView(APIView):


    def get(self,request):


        payments=Payment.objects.all()


        serializer=PaymentSerializer(


            payments,

            many=True

        )


        return Response(


            serializer.data

        )

class PaymentDetailView(APIView):


    def get(self,request,pk):


        payment=Payment.objects.get(


            id=pk

        )


        serializer=PaymentSerializer(


            payment

        )


        return Response(


            serializer.data

        )


class RefundPaymentView(APIView):


    def post(self,request):


        payment_id=request.data.get(


            'payment_id'

        )


        payment=Payment.objects.get(


            id=payment_id

        )


        payment.payment_status='Refunded'


        payment.save()


        payment.booking.payment_status='Refunded'


        payment.booking.save()


        return Response({


            "message":

            "Refund Success"

        })


class ChangePasswordView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        old_password = request.data.get(
            'old_password'
        )

        new_password = request.data.get(
            'new_password'
        )


        user = request.user


        if not user.check_password(
                old_password
        ):

            return Response({

                'error':
                'Old password incorrect'

            }, status=400)


        user.set_password(

            new_password

        )

        user.save()


        return Response({

            'message':

            'Password changed successfully'

        })


class ForgotPasswordView(APIView):


    def post(self, request):


        email = request.data.get(

            'email'

        )


        try:


            user = User.objects.get(

                email=email

            )


            token = default_token_generator.make_token(

                user

            )


            reset_link = f"http://localhost:3000/reset-password/{user.id}/{token}/"


            send_mail(

                'Reset Password',

                reset_link,

                'admin@gmail.com',

                [email]

            )


            return Response({

                'message':

                'Reset email sent'

            })


        except User.DoesNotExist:


            return Response({


                'error':

                'User not found'


            }, status=404)


class ResetPasswordView(APIView):


    def post(self, request):


        user_id = request.data.get(

            'user_id'

        )


        token = request.data.get(

            'token'

        )


        password = request.data.get(

            'password'

        )


        user = User.objects.get(

            id=user_id

        )


        if default_token_generator.check_token(

                user,

                token

        ):


            user.set_password(

                password

            )


            user.save()


            return Response({


                'message':

                'Password reset successful'


            })


        return Response({


            'error':

            'Invalid token'


        }, status=400)