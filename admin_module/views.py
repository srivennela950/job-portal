from django.shortcuts import render
from django.http import HttpResponse
from .models import Company
from .models import Job, Company,Application

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == "admin" and password == "admin123":
            return render(request, "admin_module/dashboard.html")
        else:
            return HttpResponse("Invalid Username or Password")

    return render(request, "admin_module/login.html")


def admin_dashboard(request):
    return render(request, "admin_module/dashboard.html")
from .models import User
def add_user(request):
    if request.method == "POST":
        email = request.POST.get('email')

        if User.objects.filter(email=email).exists():
            return HttpResponse("Email already exists!")

        User.objects.create(
            name=request.POST.get('name'),
            email=email,
            phone=request.POST.get('phone'),
            password=request.POST.get('password'),
            skills=request.POST.get('skills')
        )

        return HttpResponse("User Added Successfully!")

    return render(request, "admin_module/add_user.html")
def user_list(request):
    users = User.objects.all()
    return render(request, "admin_module/user_list.html", {"users": users})
def edit_user(request, id):
    user = User.objects.get(id=id)

    if request.method == "POST":
        user.name = request.POST.get('name')
        user.email = request.POST.get('email')
        user.phone = request.POST.get('phone')
        user.skills = request.POST.get('skills')
        user.save()

        return HttpResponse("User Updated Successfully!")

    return render(request, "admin_module/edit_user.html", {"user": user})
def delete_user(request, id):
    user = User.objects.get(id=id)
    user.delete()
    return HttpResponse("User Deleted Successfully!")
def company_register(request):
    if request.method == "POST":
        Company.objects.create(
            company_name=request.POST.get('company_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            password=request.POST.get('password')
        )
        return HttpResponse("Company Registered Successfully!")

    return render(request, "admin_module/company_register.html")
def company_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        company = Company.objects.filter(
            email=email,
            password=password
        ).first()

        if company:
            return render(
                request,
                "admin_module/company_dashboard.html",
                {"company": company}
            )
        else:
            return HttpResponse("Invalid Email or Password")

    return render(request, "admin_module/company_login.html")

def post_job(request):
    if request.method == "POST":
        company = Company.objects.get(
            id=request.POST.get('company_id')
        )

        Job.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            skills_required=request.POST.get('skills_required'),
            salary=request.POST.get('salary'),
            location=request.POST.get('location'),
            company=company
        )

        return HttpResponse("Job Posted Successfully!")

    return render(request, "admin_module/post_job.html")
def job_list(request):
    jobs = Job.objects.all()
    return render(request, "admin_module/job_list.html", {"jobs": jobs})
def apply_job(request):
    if request.method == "POST":
        user = User.objects.get(id=request.POST.get('user_id'))
        job = Job.objects.get(id=request.POST.get('job_id'))

        Application.objects.create(
            user=user,
            job=job
        )

        return HttpResponse("Job Applied Successfully!")

    return render(request, "admin_module/apply_job.html")
def view_applications(request):
    applications = Application.objects.all()
    return render(
        request,
        "admin_module/view_applications.html",
        {"applications": applications}
    )
def my_applications(request, user_id):
    applications = Application.objects.filter(user_id=user_id)

    return render(
        request,
        "admin_module/my_applications.html",
        {"applications": applications}
    )
def view_applicants(request):
    applications = Application.objects.all()
    return render(
        request,
        "admin_module/view_applicants.html",
        {"applications": applications}
    )
def search_jobs(request):
    jobs = Job.objects.all()

    if request.method == "GET":
        keyword = request.GET.get("keyword")

        if keyword:
            jobs = Job.objects.filter(
                title__icontains=keyword
            )

    return render(
        request,
        "admin_module/search_jobs.html",
        {"jobs": jobs}
    )
def edit_job(request, job_id):
    job = Job.objects.get(id=job_id)

    if request.method == "POST":
        job.title = request.POST.get("title")
        job.description = request.POST.get("description")
        job.skills_required = request.POST.get("skills_required")
        job.salary = request.POST.get("salary")
        job.location = request.POST.get("location")
        job.save()

        return HttpResponse("Job Updated Successfully!")

    return render(
        request,
        "admin_module/edit_job.html",
        {"job": job}
    )
def delete_job(request, job_id):
    job = Job.objects.get(id=job_id)
    job.delete()

    return HttpResponse("Job Deleted Successfully!")
from django.shortcuts import redirect

def logout_user(request):
    request.session.flush()
    return redirect('/admin_module/')