from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import FeeStructure, StudentFee, Payment
from .forms import FeeStructureForm, StudentFeeForm, PaymentForm

def is_admin(user):
    return user.role in ["ADMIN"]

@login_required
def fee_dashboard(request):
    return render(request, 'fees/dashboard.html')


@login_required
@user_passes_test(is_admin)
def fee_structure_list(request):
    data = FeeStructure.objects.all()
    return render(request, 'fees/structure_list.html', {'data': data})


@login_required
@user_passes_test(is_admin)
def fee_structure_create(request):
    form = FeeStructureForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('fee_structure_list')
    return render(request, 'fees/form.html', {'form': form})


@login_required
@user_passes_test(is_admin)
def student_fee_list(request):
    fees = StudentFee.objects.all()
    return render(request, 'fees/student_fees.html', {'fees': fees})


@login_required
@user_passes_test(is_admin)
def student_fee_create(request):
    form = StudentFeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_fee_list')
    return render(request, 'fees/form.html', {'form': form})


@login_required
def make_payment(request, pk):
    student_fee = get_object_or_404(StudentFee, pk=pk)
    form = PaymentForm(request.POST or None)

    if form.is_valid():
        payment = form.save(commit=False)
        payment.student_fee = student_fee
        payment.save()

        student_fee.paid_amount += payment.amount
        student_fee.save()

        return redirect('student_fee_list')

    return render(request, 'fees/payment.html', {'form': form, 'student_fee': student_fee})
